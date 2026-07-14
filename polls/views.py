from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from .models import Question, Choice
from django.urls import reverse
from django.db.models import F
from django.views import generic
from django.utils import timezone

class IndexView (generic.ListView):
    #latest_question_list = Question.objects.order_by("-pub_date")[:5]
    #output=", ".join([q.question_text for q in latest_question_list])
    #template = loader.get_template("polls/index.html")
    template_name="polls/index.html"
    context_object_name  = "latest_question_list"
    def get_queryset(self):
        """ return the last five published question"""
        #return Question.objects.order_by("-pub_date")[:5]
    #return render(request, "polls/index.html", context)
    #return HttpResponse ("hello world ")
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]
class DetailView(generic.DetailView):
    # try:
      #  question = Question.objects.get(pk=question_id)
#except Question.DoesNotExist:
      #  raise Http404("Question does not exist")
    #question = get_object_or_404(Question, pk=question_id)
    #return render (request,"polls/detail.html", {"question":question})    
    model = Question
    template_name = "polls/detail.html"
class ResultsView(generic.DetailView):
    #response = "You are looking at the results of question %s." 
    #return HttpResponse(response % question_id)
    #question = get_object_or_404 (Question, pk=question_id)
    #return render (request,"polls/results.html",{"question":question})
    model =Question
    template_name = "polls/results.html"

def vote(request, question_id):
    #response = "You are looking at the results of the question %s."
    #return HttpResponse(response % question_id)
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (keyError, Choice.DoesNotExist):
        #redispaly the question form
        return render(
            request,
            "polls/detail.html",
            {
                "question":question,
                "error_message":"You didn't select a choice",
            },
        )
    else:
        selected_choice.votes = F("votes")+ 1
        selected_choice.save()

        return HttpResponseRedirect(reverse("polls:results",
        args=(question.id,)))

