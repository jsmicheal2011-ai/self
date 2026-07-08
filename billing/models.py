from django.db import models
from consultation.models import Consultation

class Billing(models.Model):
    consult=models.OneToOneField(Consultation,on_delete=models.CASCADE)
    consultation_fee=models.DecimalField(max_digits=10,decimal_places=2)
    medicine_cost=models.DecimalField(max_digits=10,decimal_places=2)
    test_cost=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    total_amount=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    payment_status=models.CharField(default="Pending",choices=[('Paid',"paid"),("Pending","pending")],max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    

    def save(self, *args,**kwargs):
        self.total_amount=(self.consultation_fee + self.medicine_cost + (self.test_cost or 0)) 
        super().save(*args,**kwargs)
        
    def __str__(self):
        return self.payment_status
    
   
        



