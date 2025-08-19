# Create your views here.
from django.shortcuts import render
from .models import AirQuality
from django.utils import timezone
from datetime import timedelta
from django.core.serializers.json import DjangoJSONEncoder
import json

# def dashboard_view(request):
#     # Example data to send to the template
#     data = {
#         "labels": ["Jan", "Feb", "Mar", "Apr", "May"],
#         "values": [10, 20, 15, 25, 30],
#     }
#     return render(request, "dashboard/dashboard.html", data)
    
def dashboard_view(request):
    records = AirQuality.objects.order_by('-date')[:30]  # last 30 records
    records = list(records)[::-1]  # oldest first

    if records:
        dates = [r.date.strftime("%b %d") for r in records]
        pm25 = [r.pm25 for r in records]
        pm10 = [r.pm10 for r in records]
        ozone = [r.ozone for r in records]
        no2 = [r.no2 for r in records]
        so2 = [r.so2 for r in records]
        latest = records[-1]  # most recent record
    else:
        dates = pm25 = pm10 = ozone = no2 = so2 = []
        latest = None

    context = {
        "records_count": len(records),
        "dates": json.dumps(dates, cls=DjangoJSONEncoder),
        "pm25": json.dumps(pm25, cls=DjangoJSONEncoder),
        "pm10": json.dumps(pm10, cls=DjangoJSONEncoder),
        "ozone": json.dumps(ozone, cls=DjangoJSONEncoder),
        "no2": json.dumps(no2, cls=DjangoJSONEncoder),
        "so2": json.dumps(so2, cls=DjangoJSONEncoder),
        "latest": latest
    }
    return render(request, "dashboard/dashboard.html", context)