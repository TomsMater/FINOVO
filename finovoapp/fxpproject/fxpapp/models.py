from django.db import models

class userlogin(models.Model):
    familyid = models.IntegerField(verbose_name='Family ID')
    username = models.CharField(max_length=6, verbose_name='User Name', null=True)
    password = models.CharField(max_length=4, verbose_name='Password', null=True)



class createlogin(models.Model):
    fid = models.IntegerField(verbose_name='Family ID', default=0)
    Uname = models.CharField(max_length=6, verbose_name='User Name', null=True)
    password = models.CharField(max_length=4, verbose_name='Password', null=True)
    gender = models.CharField(max_length=10, verbose_name='Gender', null=True)
    dname = models.CharField(max_length=60, verbose_name='Name', null=True)
    email = models.EmailField(verbose_name='Email', null=True)



class addrecords(models.Model):
    familyid = models.IntegerField(verbose_name='Family ID', null=True) 
    serialnumber = models.IntegerField(verbose_name='Serial Number', null=True)
    itemspenton = models.CharField(max_length=20, verbose_name='Item Spent On', null=True)
    quantity = models.IntegerField(verbose_name='Quantity', null=True,default=0)
    totalamount = models.IntegerField(verbose_name='Total Amount', null=True)