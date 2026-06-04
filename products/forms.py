# products/forms.py
from django import forms
from .models import Order

class OrderForm(forms.ModelForm):

    class Meta:
        model  = Order
        # product iyo total_price views.py ayaa u xisaabiya
        fields = ['customer_name', 'phone', 'address', 'email', 'quantity']

    def __init__(self, *args, **kwargs):
        # product-ka waxaan u gudbinaa xaqiijinta tirada
        self.product = kwargs.pop('product', None)
        super().__init__(*args, **kwargs)

        # Naqshadaynta Bootstrap-ka loo daro si otomaatig ah
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def clean_quantity(self):
        qty = self.cleaned_data.get('quantity')

        if qty is None or qty < 1:
            raise forms.ValidationError("Tirada waa inay ahaataa 1 ama ka badan.")

        if self.product and qty > self.product.stock:
            raise forms.ValidationError(
                f"Kaydka waxaa ku jira {self.product.stock} oo kaliya."
            )

        return qty

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()

        # Xaqiiji inuu ahaado tiro iyo 7+ xaraf
        digits = phone.replace('+', '').replace(' ', '')
        if not digits.isdigit():
            raise forms.ValidationError("Telefoonka waa inuu ahaado tiro kaliya.")
        if len(digits) < 7:
            raise forms.ValidationError("Telefoonka waa inuu ahaado 7 number ama ka badan.")

        return phone