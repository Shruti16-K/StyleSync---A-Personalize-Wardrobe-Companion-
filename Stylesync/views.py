from django.shortcuts import render
from .models import MakeupShade

def Home(request):
    return render(request, 'Home.html')
def KnowYourself(request):
    return render(request, 'KnowYourself.html')
def About(request):
    return render(request, 'About.html')
def Makeup(request):
    return render(request, 'Makeup.html')
def Matchup(request):
    return render(request, 'Matchup.html')
def Accessories(request):
    return render(request, 'Accessories.html')


# def makeup_suggestions(request):
#     if request.method == 'GET':
#         skin_tone = request.GET.get('skin_tone')
#         undertone = request.GET.get('undertone')
        
#         if skin_tone and undertone:
#             suggestions = MakeupShade.objects.filter(skin_tone=skin_tone, undertone=undertone)
#             return render(request, 'suggestions.html', {'suggestions': suggestions})
        
#     return render(request, 'select_options.html')


# For Makeup Shades
# def makeup_suggestions(request):
#     skintone = request.GET.get('skintone')
#     undertone = request.GET.get('undertone')

#     if skintone and undertone:
#         base_shades = MakeupShade.objects.filter(shade_type='base', skintone=skintone, undertone=undertone)
#         concealers = MakeupShade.objects.filter(shade_type='concealer', skintone=skintone, undertone=undertone)
#         lipsticks = MakeupShade.objects.filter(shade_type='lipstick', skintone=skintone, undertone=undertone)
#     else:
#         base_shades = concealers = lipsticks = []

#     context = {
#         'base_shades': base_shades,
#         'concealers': concealers,
#         'lipsticks': lipsticks,
#     }

#     return render(request, 'makeup.html', context)
