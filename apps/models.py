from django.db.models import Model, CharField, PositiveIntegerField, IntegerField, DateField
from rest_framework.fields import DecimalField


class Currency(Model):
    code = PositiveIntegerField()
    Ccy = CharField()
    CcyNm_RU = CharField()
    CcyNm_UZ = CharField()
    CcyNm_UZC = CharField()
    CcyNm_EN = CharField()
    Nominal = PositiveIntegerField()
    Rate = DecimalField(max_digits=10, decimal_places=2)
    Diff = IntegerField()
    Date = DateField()