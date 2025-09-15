from django import forms  
from Adventures.models import Post  




class BlogPost(forms.ModelForm):


    class Meta:
        model=Post
        fields='__all__'