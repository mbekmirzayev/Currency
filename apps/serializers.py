from rest_framework.exceptions import ValidationError
from rest_framework.fields import IntegerField, CharField, FloatField, DecimalField
from rest_framework.serializers import Serializer


class CurrencySerializer(Serializer):
    id = IntegerField()
    Code = CharField()
    Ccy = CharField()
    CcyNm_UZ = CharField()
    Rate = FloatField()
    Diff = FloatField()
    Date = CharField()


class ConvertSerializer(Serializer):
    from_currency = CharField(max_length=3)
    to_currency = CharField(max_length=3)
    amount = DecimalField(max_digits=20, decimal_places=2)

    def validate(self, data):
        if data["from_currency"] == data["to_currency"]:
            raise ValidationError("Currencies must be different")
        return data
