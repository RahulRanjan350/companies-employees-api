from django.http import HttpResponse,JsonResponse

def home_page(request):
    print("Homepage requested :")
    frinds=[
        'Rahul',
        'Ranjan',
        'Priya',
        'Aman'
    ]
    return JsonResponse(frinds, safe=False)
