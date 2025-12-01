from django.shortcuts import render, redirect
from .models import Question, Choice

def landing_page(request):
    return render(request, 'quiz/landing.html')

def quiz_page(request):
    questions = Question.objects.all()
    if request.method == 'POST':
        thrill = 0
        comfort = 0
        balanced = 0
        for q in questions:
            choice_id = int(request.POST.get(f'question_{q.id}'))
            choice = Choice.objects.get(id=choice_id)
            thrill += choice.thrill_score
            comfort += choice.comfort_score
            balanced += choice.balanced_score
        
        # Determine result type
        max_score = max(thrill, comfort, balanced)
        if max_score == thrill:
            result = 'thrill'
        elif max_score == comfort:
            result = 'comfort'
        else:
            result = 'balanced'
        
        return redirect('result', result_type=result)

    return render(request, 'quiz/quiz.html', {'questions': questions})

def result_page(request, result_type):
    return render(request, 'quiz/result.html', {'result_type': result_type})
