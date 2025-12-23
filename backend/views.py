from inertia import render


def home(request):
    return render(request, "Index")


def button_demo(request):
    return render(request, "ButtonDemo")
