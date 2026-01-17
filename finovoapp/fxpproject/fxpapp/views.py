from django.shortcuts import render, redirect
from .forms import addrecordsform, createloginform, loginform
from .models import createlogin, addrecords, userlogin

def signup_view(request):
    if request.method == "POST":
        cr_login = createloginform(request.POST)
        if cr_login.is_valid():
            cr_login.save()
            return redirect('/login/')
    else:
        new_form = createloginform()
        return render(request, 'signup.html', {'create_data': new_form})


def login_view(request):
    if request.method == "POST":
        familyid = request.POST.get('familyid')
        uid = request.POST.get('username')
        pwd = request.POST.get('password')
        user = createlogin.objects.filter(fid=familyid, Uname=uid, password=pwd).first()
        
        if user:
            request.session['fid'] = user.fid
            return redirect("/dashboard/")
        else:
            return redirect("/login/")
    else:
        new_form = loginform()
        return render(request, 'login.html', {'login_data': new_form})




def homepage(request):
    return render(request, 'home.html')

def dev(request):
    return render(request,'developers.html')

def userdashboard(request):
    current_family_id = request.session.get('fid')
    
    #filterbyfid
    if current_family_id:
        data = addrecords.objects.filter(familyid=current_family_id)
    else:
        return redirect('login')
        
    return render(request, 'userpage.html', {'records': data})

def error_view(request): 
    return render(request, 'error.html')

def fnlogout(request):
    request.session.clear()
    return redirect('/') 







def view_records(request):
    #getfid
    current_family_id = request.session.get('fid')
    
    #filterbyfid
    if current_family_id:
        data = addrecords.objects.filter(familyid=current_family_id)
    else:
        return redirect('login')
        
    return render(request, 'view_records.html', {'records': data})



def add_record(request):
    current_family_id = request.session.get('fid')
    
    if request.method == "POST":
        form = addrecordsform(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.familyid = current_family_id
            record.save()
            return redirect('dashboard')
    else:
        form = addrecordsform()
        
    return render(request, 'add_record.html', {'form': form})





