# alerts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Alert
from .forms import AlertForm

@login_required
def alerts_home(request):
    status = request.GET.get("status")
    qs = Alert.objects.order_by('-created_at')
    if status in {"open", "in_progress", "closed"}:
        qs = qs.filter(status=status)
    return render(request, "alerts/home.html", {
        "alerts": qs,
        "status": status or "",
    })

@login_required
def alert_new(request):
    if request.method == "POST":
        form = AlertForm(request.POST)
        if form.is_valid():
            alert = form.save(commit=False)
            alert.created_by = request.user
            alert.save()
            messages.success(request, "Alerta creada correctamente.")
            return redirect("alerts:home")
        messages.error(request, "Revisa los campos marcados.")
    else:
        form = AlertForm()
    return render(request, "alerts/new.html", {"form": form})

@login_required
def alerts_geojson(request):
    status = request.GET.get("status")
    qs = Alert.objects.all()
    if status in {"open", "in_progress", "closed"}:
        qs = qs.filter(status=status)

    features = []
    for a in qs:
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [float(a.lng), float(a.lat)]},
            "properties": {
                "id": a.id,
                "title": a.title,
                "description": a.description or "",
                "status": a.get_status_display(),
                "status_value": a.status,
                "created_by": a.created_by.username,
                "created_at": a.created_at.strftime("%d/%m/%Y %H:%M"),
            }
        })
    return JsonResponse({"type": "FeatureCollection", "features": features})
