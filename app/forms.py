from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import Feedback, Souvenir

User = get_user_model()

class RegisterForm(UserCreationForm):
    # Email теперь НЕОБЯЗАТЕЛЕН
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email (необязательно)'
        }),
        error_messages={'invalid': 'Введите корректный email адрес'}
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Имя пользователя'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Настраиваем поля паролей
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Пароль',
            'autocomplete': 'new-password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Подтвердите пароль',
            'autocomplete': 'new-password'
        })
        
        # Делаем поля обязательными (кроме email)
        self.fields['username'].required = True
        self.fields['password1'].required = True
        self.fields['password2'].required = True
        
        # Убираем помощь по паролю (она будет в шаблоне)
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None
        
        # Убираем автоматическую проверку уникальности email (так как он необязательный)
        self.fields['email'].validators = []
    
    def clean_email(self):
        """Валидация email - если указан, проверяем уникальность"""
        email = self.cleaned_data.get('email')
        
        # Если email не указан - возвращаем пустую строку
        if not email:
            return ''
            
        # Если email указан - проверяем уникальность
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот email уже используется')
        
        return email
    
    def clean(self):
        """Дополнительная валидация всей формы"""
        cleaned_data = super().clean()
        
        # Если email указан - проверяем его корректность
        email = cleaned_data.get('email')
        if email and '@' not in email:
            self.add_error('email', 'Введите корректный email адрес')
        
        return cleaned_data
    
    def save(self, commit=True):
        """Сохранение пользователя с необязательным email"""
        user = super().save(commit=False)
        
        # Обработка email: если пустое значение, сохраняем как пустую строку
        email = self.cleaned_data.get('email')
        user.email = email if email else ''
        
        if commit:
            user.save()
            # Нужно сохранить ManyToMany отношения если они есть
            self.save_m2m()
            
        return user

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Имя пользователя'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Пароль'
        })
    )

class FeedbackForm(forms.ModelForm):
    RATING_CHOICES = [
        (1, '1 звезда'),
        (2, '2 звезды'),
        (3, '3 звезды'),
        (4, '4 звезды'),
        (5, '5 звезд'),
    ]
    
    rating = forms.ChoiceField(
        choices=RATING_CHOICES,
        widget=forms.RadioSelect(),
        label="Оценка",
        required=True
    )
    
    class Meta:
        model = Feedback
        fields = ['rating', 'content']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 4, 
                'class': 'form-control',
                'placeholder': 'Напишите ваш отзыв здесь...'
            }),
        }
        labels = {
            'content': 'Ваш отзыв',
        }

class SouvenirSearchForm(forms.Form):
    category = forms.ChoiceField(
        choices=[('', 'Все категории')] + Souvenir.CATEGORIES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    min_price = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'От'})
    )
    max_price = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'До'})
    )