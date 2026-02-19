import requests
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from decimal import Decimal
from .serializers import ConvertSerializer

CBU_URL = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"


def get_cbu_data():
    response = requests.get(CBU_URL)
    if response.status_code == 200:
        data = response.json()
        uzs = {
            "id": 0, "Code": "000", "Ccy": "UZS",
            "CcyNm_UZ": "O'zbek so'mi", "Rate": "1",
            "Diff": "0", "Date": ""
        }
        data.append(uzs)
        return data
    return None


class CurrencyListView(APIView):
    def get(self, request):
        data = get_cbu_data()
        if data:
            return Response(data)
        return Response({"error": "data "}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ExchangeView(APIView):
    serializer_class = ConvertSerializer
    def post(self, request):
        serializer = ConvertSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(status=status.HTTP_400_BAD_REQUEST)

        from_ccy = serializer.validated_data["from_currency"].upper()
        to_ccy = serializer.validated_data["to_currency"].upper()
        amount = serializer.validated_data["amount"]

        data = get_cbu_data()
        if not data:
            return Response({"error": "Connection error"}, status=500)

        from_val = next((item for item in data if item["Ccy"] == from_ccy), None)
        to_val = next((item for item in data if item["Ccy"] == to_ccy), None)

        if not from_val or not to_val:
            return Response({"error": "Currency code not found"}, status=400)


        res_value = (amount * Decimal(str(from_val['Rate']))
                     ) / Decimal(str(to_val['Rate']))

        return Response({
            "from": from_ccy,
            "to": to_ccy,
            "amount": amount,
            "result": round(res_value, 2),
            "date": from_val.get("Date")
        })
