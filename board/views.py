from django.shortcuts import render, redirect, get_object_or_404
from .models import AnalogLog

def log_list(request):
    logs = AnalogLog.objects.all().order_by('-created_at')
    return render(request, 'board/log_list.html', {'logs': logs})

def log_create(request):
    if request.method == "POST":
        photo = request.FILES.get('photo')
        description = request.POST.get('description', '') # 설명란 데이터 가져오기
        if photo:
            # 사진과 설명을 함께 저장합니다.
            AnalogLog.objects.create(photo=photo, description=description)
            return redirect('log_list')
    return render(request, 'board/log_form.html', {'is_edit': False})

def log_update(request, pk):
    log = get_object_or_404(AnalogLog, pk=pk)
    if request.method == "POST":
        photo = request.FILES.get('photo')
        description = request.POST.get('description', '') # 수정된 설명 가져오기
        
        if photo:
            log.photo = photo
        
        log.description = description # 설명 업데이트
        log.save()
        return redirect('log_list')
    return render(request, 'board/log_form.html', {'log': log, 'is_edit': True})

def log_delete(request, pk):
    log = get_object_or_404(AnalogLog, pk=pk)
    if request.method == "POST":
        log.delete()
    return redirect('log_list')
