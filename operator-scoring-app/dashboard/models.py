from django.db import models
from django.db.models import Avg, Count, Max, Min, StdDev, Variance
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone

class Operator(models.Model):
    opidno = models.IntegerField(primary_key=True)
    name   = models.CharField(max_length=20)
    status = models.CharField(max_length=10)

    def avg_score(self):
        return self.calibrationevent_set.aggregate(Avg('score'))['score__avg']
    def count_score(self):
        return self.calibrationevent_set.aggregate(Count('score'))['score__count']
    def max_score(self):
        return self.calibrationevent_set.aggregate(Max('score'))['score__max']
    def min_score(self):
        return self.calibrationevent_set.aggregate(Min('score'))['score__min']
    def stddev_score(self):
        return self.calibrationevent_set.aggregate(StdDev('score'))['score__stddev']
    def var_score(self):
        return self.calibrationevent_set.aggregate(Variance('score'))['score__variance']

class CalibrationEvent(models.Model):
    class StationChoice(models.TextChoices):
        STATION_1 = "1", "Station 1"
        STATION_2 = "2", "Station 2"
        STATION_3 = "3", "Station 3"
        STATION_4 = "4", "Station 4"
        STATION_5 = "V", "DTVERSA"

    # class TargetChoice(models.TextChoices):
    #     DICE   = "dice"        ,"Dice"
    #     FADGI  = "fadgi"       , "Fadgi"
    #     OBJECT = "object level", "Object Level"

    class SideChoice(models.TextChoices):
        RIGHT  = "right" ,"right"
        LEFT   = "left"  ,"left"
        CENTER = "center","center"

    idno     = models.AutoField(primary_key=True)
    opidno   = models.ForeignKey(Operator, on_delete=models.CASCADE, to_field='opidno')
    station  = models.CharField(max_length=10, choices=StationChoice.choices)
    date     = models.DateTimeField(default=timezone.now)
    # target   = models.CharField(max_length=15, choices=TargetChoice.choices, null=True)
    side   = models.CharField(max_length=10, choices=SideChoice.choices, null=True)
    score    = models.FloatField(default=0, validators=[MaxValueValidator(100), MinValueValidator(0)])
 
    def global_avg(cls):
        return cls.objects.aggregate(Avg('score'))['score__avg']
    def global_count(cls):
        return cls.objects.aggregate(Count('score'))['score__count']
    def global_max(cls):
        return cls.objects.aggregate(Max('score'))['score__max']
    def global_min(cls):
        return cls.objects.aggregate(Min('score'))['score__min']
    def global_stddev(cls):
        return cls.objects.aggregate(StdDev('score'))['score__stddev']
    def global_var(cls):
        return cls.objects.aggregate(Variance('score'))['score__variance']

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(score__gte=0, score__lte=100),
                name='score_range_check'
            )
        ]