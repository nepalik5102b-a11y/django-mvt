from django.db import models


# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=200)
    age=models.IntegerField()
    email=models.EmailField()
    message=models.TextField()


from django.core.validators import MaxLengthValidator,MinLengthValidator,MaxValueValidator,MinValueValidator
from datetime import datetime
from multiselectfield import MultiSelectField
from phonenumber_field.modelfields import PhoneNumberField
import uuid


GENDER_FIELDS = (
    ("male", "male"),
    ("female", "female"),
    ("others", "others"),
)

SUBJECT_FIELDS = (
    ("django", "django"),
    ("mern", "mern"),
    ("python", "python"),
)
class Contact(models.Model):
    iswork=models.BooleanField(verbose_name="click here if it work")
    name=models.CharField(max_length=200,validators=[MinLengthValidator(4)])
    message=models.TextField(blank=True)
    age=models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(100)])
    stock=models.IntegerField(default=0)
    # stock=models.BigIntegerField()
    # stock=models.SmallIntegerField()
    stock=models.PositiveSmallIntegerField()
    email=models.EmailField(null=True,unique=True)
    image=models.ImageField(upload_to="images")
    file=models.FileField(upload_to="file")
    dob=models.DateField(default=datetime.now())
    date1=models.DateTimeField(default=datetime.now(),null=True)
    created_at=models.DateField(auto_now_add=True,null=True)
    update_at=models.DateField(auto_now=True,null=True)
    gender=models.CharField(max_length=10,choices = GENDER_FIELDS,null=True)
    subject=MultiSelectField(choices=SUBJECT_FIELDS,null=True)
    phone_number=PhoneNumberField(blank=True,region='NP')
    product_key=models.UUIDField(default=uuid.uuid4(),editable=False)

    def __str__(self):
        return self.name

class Interest(models.Model):
        title=models.CharField(max_length=200)

        def __str__(self):
            return self.title

class City(models.Model):
        title=models.CharField(max_length=200)

        def __str__(self):
            return self.title
        
class Person(models.Model):
        name=models.CharField(max_length=200)
        interest=models.ManyToManyField(Interest)
        city=models.ForeignKey(City,on_delete=models.CASCADE)

        def __str__(self):
              return self.name
        
class Profile(models.Model):
      person=models.OneToOneField(Person,on_delete=models.CASCADE)
      bio=models.TextField()
      profile_picture=models.ImageField(upload_to="images")


      def __str__(self):
            return self.person.name
        





    

    
