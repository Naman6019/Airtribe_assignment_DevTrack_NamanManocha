import json
import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

REPORTERS_FILE = 'reporters.json'
ISSUES_FILE = 'issues.json'

def read_json_file(filepath):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def write_json_file(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

@csrf_exempt
def reporters_view(request):
    if request.method == 'GET':
        reporters = read_json_file(REPORTERS_FILE)
        reporter_id = request.GET.get('id')
        
        if reporter_id:
            try:
                reporter_id = int(reporter_id)
            except ValueError:
                return JsonResponse({'error': 'Invalid ID format'}, status=400)
                
            for reporter in reporters:
                if reporter.get('id') == reporter_id:
                    return JsonResponse(reporter, status=200)
            return JsonResponse({'error': 'Reporter not found'}, status=404)
            
        return JsonResponse(reporters, safe=False, status=200)
        
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            reporter = Reporter(
                id=data.get('id'),
                name=data.get('name'),
                email=data.get('email'),
                team=data.get('team')
            )
            reporter.validate()
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except Exception:
            return JsonResponse({'error': 'Invalid payload'}, status=400)
            
        reporters = read_json_file(REPORTERS_FILE)
        reporter_dict = reporter.to_dict()
        reporters.append(reporter_dict)
        write_json_file(REPORTERS_FILE, reporters)
        
        return JsonResponse(reporter_dict, status=201)
        
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def issues_view(request):
    if request.method == 'GET':
        issues = read_json_file(ISSUES_FILE)
        
        issue_id = request.GET.get('id')
        if issue_id:
            try:
                issue_id = int(issue_id)
            except ValueError:
                return JsonResponse({'error': 'Invalid ID format'}, status=400)
                
            for issue in issues:
                if issue.get('id') == issue_id:
                    return JsonResponse(issue, status=200)
            return JsonResponse({'error': 'Issue not found'}, status=404)
            
        status_filter = request.GET.get('status')
        if status_filter:
            filtered_issues = [issue for issue in issues if issue.get('status') == status_filter]
            return JsonResponse(filtered_issues, safe=False, status=200)
            
        return JsonResponse(issues, safe=False, status=200)
        
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            priority = data.get('priority')
            
            kwargs = {
                'id': data.get('id'),
                'title': data.get('title'),
                'description': data.get('description'),
                'status': data.get('status'),
                'priority': priority,
                'reporter_id': data.get('reporter_id')
            }
            
            if priority == 'critical':
                issue = CriticalIssue(**kwargs)
            elif priority == 'low':
                issue = LowPriorityIssue(**kwargs)
            else:
                issue = Issue(**kwargs)
                
            issue.validate()
            
        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except Exception as e:
            return JsonResponse({'error': 'Invalid payload'}, status=400)
            
        issues = read_json_file(ISSUES_FILE)
        issue_dict = issue.to_dict()
        
        issues.append(issue_dict)
        write_json_file(ISSUES_FILE, issues)
        
        response_data = issue_dict.copy()
        response_data['message'] = issue.describe()
        
        return JsonResponse(response_data, status=201)
        
    return JsonResponse({'error': 'Method not allowed'}, status=405)
