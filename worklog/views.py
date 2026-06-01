from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from .models import UserProfile, JiraQueryConfig, TypeOfWork, CommentTemplate
from .services.jira_client import JiraClient
from django.utils import timezone
import calendar
import json

@login_required
def dashboard(request):
    user = request.user
    error_message = None
    types_of_work = []
    comment_templates = {}

    try:
        profile = user.profile
        if not profile.jira_username:
            error_message = "Chưa cấu hình tài khoản Jira. Vui lòng cập nhật Username trong phần Admin."
        else:
            if profile.product:
                templates = CommentTemplate.objects.filter(product=profile.product) | CommentTemplate.objects.filter(product__isnull=True)
            else:
                templates = CommentTemplate.objects.filter(product__isnull=True)
                
            for t in templates:
                comment_templates[t.type_of_work.id] = t.template_string

            types_of_work = TypeOfWork.objects.all()
            
    except UserProfile.DoesNotExist:
        error_message = "Tài khoản của bạn chưa được liên kết UserProfile. Vui lòng báo Admin cấu hình."

    now = timezone.now()
    current_month_name = now.strftime("%B %Y")

    context = {
        'current_month_name': current_month_name,
        'error_message': error_message,
        'types_of_work': types_of_work,
        'comment_templates_json': json.dumps(comment_templates),
    }
    return render(request, 'worklog/dashboard.html', context)

@login_required
def load_issues(request):
    user = request.user
    profile = user.profile
    jira_password = request.headers.get('X-Jira-Password')
    
    if not jira_password:
        return HttpResponse('<div class="text-center py-10 text-red-500 font-bold">Lỗi: Không tìm thấy Jira Password. Vui lòng tải lại trang và nhập mật khẩu.</div>', status=400)
        
    now = timezone.now()
    num_days = calendar.monthrange(now.year, now.month)[1]
    
    jql_string = ""
    if profile.product:
        config = JiraQueryConfig.objects.filter(product=profile.product, is_active=True).first()
        if config:
            jql_string = config.jql_string

    try:
        client = JiraClient(username=profile.jira_username, password=jira_password)
        fetched_issues = client.get_issues(jql=jql_string)
        
        issues = []
        days_data = []
        daily_totals = {day: 0 for day in range(1, num_days + 1)}
        grand_total = 0
        
        for issue in fetched_issues:
            issue['row_total'] = 0
            issue['daily_logs'] = {day: "" for day in range(1, num_days + 1)}
            
            for wl in issue.get('worklogs', []):
                day = wl.get('date')
                seconds = wl.get('time_spent_seconds', 0)
                if day in issue['daily_logs']:
                    issue['row_total'] += seconds
                    daily_totals[day] += seconds
                    grand_total += seconds
                    
                    h = seconds / 3600
                    issue['daily_logs'][day] = f"{int(h)}h" if h.is_integer() else f"{h:.1f}h"
            
            r_hours = issue['row_total'] / 3600
            issue['row_total_str'] = f"{int(r_hours)}h" if r_hours.is_integer() else f"{r_hours:.1f}h"
            issue['cells'] = [{'day': d, 'time_str': issue['daily_logs'][d]} for d in range(1, num_days + 1)]
            issues.append(issue)
        
        for day in range(1, num_days + 1):
            seconds = daily_totals[day]
            day_str = ""
            if seconds > 0:
                h = seconds / 3600
                day_str = f"{int(h)}h" if h.is_integer() else f"{h:.1f}h"
            days_data.append({'day': day, 'total_str': day_str})
            
        g_hours = grand_total / 3600
        grand_total_str = f"{int(g_hours)}h" if g_hours.is_integer() else f"{g_hours:.1f}h"
        
        context = {
            'issues': issues,
            'days_data': days_data,
            'grand_total_str': grand_total_str
        }
        return render(request, 'worklog/partials/calendar_grid.html', context)
    except Exception as e:
        return HttpResponse(f'<div class="text-center py-10 text-red-500 font-bold">Lỗi gọi API: {str(e)}</div>', status=500)

@login_required
def log_work(request):
    if request.method == "POST":
        issue_key = request.POST.get('issue_key')
        day = request.POST.get('day')
        time_spent = request.POST.get('time_spent')
        comment = request.POST.get('comment')
        jira_password = request.headers.get('X-Jira-Password')
        
        if not jira_password:
            return HttpResponse('<span class="text-red-500">Thiếu Jira Password</span>', status=400)
            
        try:
            profile = request.user.profile
            client = JiraClient(username=profile.jira_username, password=jira_password)
            
            success = client.add_worklog(issue_id=issue_key, time_spent=time_spent, comment=comment)
            
            if success:
                html = f"""
                <td id="cell-{issue_key}-{day}" hx-swap-oob="true" class="px-1 py-3 text-sm text-center text-gray-500 border-r border-gray-100 hover:bg-blue-100 cursor-pointer transition-colors" @click="openModal('{issue_key}', '{day}')">
                    <div class="w-full h-full flex items-center justify-center font-bold text-blue-700 bg-blue-100 rounded-sm">
                        {time_spent}
                    </div>
                </td>
                """
                return HttpResponse(html)
            else:
                return HttpResponse('<span class="text-red-500">API Error</span>', status=400)
        except Exception as e:
            return HttpResponse(f'<span class="text-red-500">{str(e)}</span>', status=500)
            
    return HttpResponse("Invalid request", status=400)
