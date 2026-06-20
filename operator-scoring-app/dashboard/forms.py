from django import forms
from .models import CalibrationEvent, Operator

class CalibrationEventForm(forms.ModelForm):
    # override the operator id to be a text input for names
    opidno = forms.CharField(
        label="Operator Name",
        widget=forms.TextInput(attrs={
            'placeholder' : 'Enter Operator First Name',
            'class' : 'form-input',
            'autocomplete' : 'off',
            'spellcheck' : 'false',
            'list': 'operators',
        })
    )

    station = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={
            'placeholder' : '1,2,3,4 or V=DTVERSA',
            'class' : 'form-input',
            'list':'stations',
        })
    )

    side = forms.CharField(
         max_length=15,
         widget=forms.TextInput(attrs={
              'placeholder' : 'right, left or center',
              'class' : 'form-input',
              'list' : 'targets',
         })
    )

    date = forms.DateTimeField(
        required=False,
        input_formats=['%Y-%m-%d_T%H:%M:%S', '%Y-%m-%dT%H:%M'],
        widget=forms.DateTimeInput(attrs={
            'type': 'datetime-local',
            'class': 'form-input',
        })
    )

    # target = forms.CharField(
    #      max_length=15,
    #      widget=forms.TextInput(attrs={
    #           'placeholder' : 'dice, fadgi, object level',
    #           'class' : 'form-input',
    #           'list' : 'targets',
    #      })
    # )

    # so you can enter names
    def clean_opidno(self):
        name_input = self.cleaned_data.get('opidno')
        name_input = name_input.strip()
        
        # find operator by name (case-insensitive)
        try:
            operator = Operator.objects.get(name__iexact=name_input)
            return operator  # Return the operator
        except Operator.DoesNotExist:
            # Get all operator names for a helpful error message
            available_names = list(Operator.objects.values_list('name', flat=True))
            raise forms.ValidationError(
                f"No operator found with name '{name_input}'. "
                f"Available operators: {', '.join(available_names)}"
            )
    
    def clean_station(self):
         station_input = self.cleaned_data.get('station')
         station_input = station_input.strip().upper()
         return station_input
    
    def clean_side(self):
         side_input = self.cleaned_data.get('side')
         side_input = side_input.strip().lower()
         return side_input
    
    # def clean_target(self):
    #      target_input = self.cleaned_data.get('target')
    #      target_input = target_input.strip().lower()
    #      return target_input
    
    class Meta:
        model = CalibrationEvent
        fields = ['opidno','station','date','side','score']
        widgets ={
            'score' : forms.TextInput(attrs={
                'placeholder' : 'Score (0-100)',
                'class' : 'form-input',
                'min' : '0',
                'max' : '100'
            }),
        }

class OperatorForm(forms.ModelForm):
        class Meta:
             model = Operator
             fields = ['name','status']
             widgets = {
                  'name': forms.TextInput(attrs={
                       'class' : 'form-input',
                       'placeholder' : 'Enter new opeartor name',
                       'autocomplete' : 'off',
                       'spellcheck' : 'false'
                  }),
                  'status': forms.TextInput(attrs={
                       'class' : 'form-input',
                       'placeholder' : 'Is a Traiener? [YES/NO]'
                  })
             }