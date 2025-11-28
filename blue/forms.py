from django.forms import ModelForm
from .models import BluePost

class BluePostForm(ModelForm):
    
    class Meta:
        
        model = BluePost
        fields = ['category', 'title', 'comment', 'image1', 'image2']