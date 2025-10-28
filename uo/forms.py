from django import forms
from django.contrib.auth.models import User
from .models import UE


class UEForm(forms.ModelForm):
    class Meta:
        model = UE
        fields = [
            "titre",
            "description",
            "cm",
            "td",
            "tp",
            "credits",
            "formations",
            "responsables",
        ]
        widgets = {
            "formations": forms.CheckboxSelectMultiple(),
            "responsables": forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["responsables"].queryset = User.objects.filter(
            ue_responsables__isnull=False
        ).distinct()
        self.fields["responsables"].label_from_instance = (
            lambda obj: f"{obj.first_name} {obj.last_name}"
        )
