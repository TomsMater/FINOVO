from django import forms
from .models import createlogin,userlogin, addrecords
 

class createloginform(forms.ModelForm):
    class Meta:
        model=createlogin
        fields='__all__'

class loginform(forms.ModelForm):
    class Meta:
        model=userlogin
        fields='__all__'




#addrecord

class addrecordsform(forms.ModelForm):
    class Meta:
        model = addrecords
        fields = ['serialnumber', 'itemspenton', 'quantity', 'totalamount']