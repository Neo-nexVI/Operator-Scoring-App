from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect, JsonResponse, HttpResponse
from django.core.paginator import Paginator
from django.db import models

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.generics import ListAPIView, RetrieveUpdateAPIView


from .models import CalibrationEvent, Operator
from .forms import CalibrationEventForm, OperatorForm
from .serializers import CalibrationEventSerializer

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.offline import plot
from plotly.subplots import make_subplots


@api_view(['GET'])
def api_overview(request):
    api_url = {
        'list':'/events/',
        'update':'/events/<int:pk>/',
    }
    return Response(api_url)

class CalibrationEventList(ListAPIView):
    queryset = CalibrationEvent.objects.select_related('opidno').order_by('-idno')
    serializer_class = CalibrationEventSerializer

class CalibrationEventUpdate(RetrieveUpdateAPIView):
    queryset = CalibrationEvent.objects.select_related('opidno')
    serializer_class = CalibrationEventSerializer

# @api_view(['GET'])
# def CalibrationEventList(request):
#     CalibrationEvents = CalibrationEvent.objects.all().order_by('-idno')
#     serializer = CalibrationEventSerializer(CalibrationEvents, many=True)
#     return Response(serializer.data)

def home(request): #home page
    return render(request, 'dashboard/index.html')

def add_calibration(request): # add a new event
    if request.method == 'POST':
        form = CalibrationEventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('calibration_list')
    else:
        form = CalibrationEventForm()
    
    operators = Operator.objects.all()
    
    return render(request, "dashboard/form.html", {
        "form":form,
        "operators": operators,
        })

def calibration_list(request): #view all records
    calibration = CalibrationEvent.objects.select_related('opidno').order_by('-idno')
    paginator = Paginator(calibration, 100)
    page_num = request.GET.get('page')
    page_obj = paginator.get_page(page_num)
    print(f'DEBUG: found {calibration.count()} calibration')
    return render(request, 'dashboard/results.html', {
        'operators' : page_obj,
        'page_obj' : page_obj,
        'total_count' : calibration.count()
        })

def stats(request):
    operators = Operator.objects.all()

    operator_list = []
    for operator in operators:
        operator_list.append({
            'name' : operator.name,
            'avg': operator.avg_score(),
            'count': operator.count_score(),
            'max' : operator.max_score(),
            'min' : operator.min_score(),
            'stddev' : operator.stddev_score(),
            'var' : operator.var_score(),
        })
    return render(request, 'dashboard/stats.html', {'operators': operator_list})

# def test_stats(request):
#     operators = Operator.objects.all()

#     result = ''
#     for operator in operators:
#         avg = operator.avg_score()
#         result += f"{operator.name}: {avg}<br>"
#         # print(f"{operator.name}: {avg}")
#     return HttpResponse(result)

def add_operator(request): #enter new operator
    if request.method == 'POST':
        form = OperatorForm(request.POST)
        if form.is_valid():
            max_id = Operator.objects.aggregate(models.Max('opidno'))['opidno__max'] or 0
            operator = form.save(commit=False)
            operator.opidno = max_id + 1
            operator.save()
            return redirect('add_operator')
    else:
        form = OperatorForm()
    return render(request, 'dashboard/add_operator.html', {'form':form})

def dashboard(request):
    data = pd.DataFrame(list(
        CalibrationEvent.objects.
        select_related('opidno_id')
        .values('opidno__name', 'score','station','date','idno')))

    violin_fig = px.violin(
        data, 
        x='opidno__name', 
        y='score',
        color='opidno__name',
        box=True,
        points='all',
        violinmode='overlay',
    )

    violin_fig.update_xaxes(
    rangeslider_visible=True
    )

    histo_fig = px.histogram(
        data,
        x='score',
        nbins=100,
        hover_data=data.columns,
        text_auto=True,
    )

    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('violin','histogram'),
        vertical_spacing=0.15
    )

    for trace in violin_fig.data:
        fig.add_trace(trace, row=1, col=1)

    for trace in histo_fig.data:
        fig.add_trace(trace, row=2, col=1)

    fig.update_layout(
        title='Violin & Histogram Graphs',
        width=1500,
        height=900,
        showlegend=False
    )
    graph = plot(fig, output_type='div', include_plotlyjs=False)
    return render(request, 'dashboard/dashboard.html', {'graph':graph})
