from django import forms
from .models import MonthlyWorkoutSummary, UserProfile
from .models import DietProgress

class MonthlyDietProgressForm(forms.ModelForm):
    class Meta:
        model = DietProgress
        fields = '__all__'
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 2}),
            'month': forms.TextInput(attrs={'placeholder': 'e.g. April 2025'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user'].queryset = UserProfile.objects.all()
        self.fields['user'].label_from_instance = lambda obj: f"{obj.name} ({obj.fitness_goal})"




class MonthlyWorkoutSummaryForm(forms.ModelForm):
    class Meta:
        model = MonthlyWorkoutSummary
        fields = [
            'user', 'age', 'fitness_goal',
            'start_weight', 'end_weight',
            'completed', 'special_needs', 'month'
        ]
        widgets = {
            'month': forms.TextInput(attrs={'placeholder': 'e.g., April 2025'}),
            'special_needs': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user'].queryset = UserProfile.objects.all()
        self.fields['user'].label_from_instance = lambda obj: f"{obj.name} ({obj.fitness_goal})"
