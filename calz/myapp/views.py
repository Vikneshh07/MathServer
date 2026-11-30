from django.shortcuts import render

def churn_rate(request):
    result = ""

    if request.method == "POST":
        try:
            customer_lost = float(request.POST.get('customer_lost'))
            initial_customer = float(request.POST.get('initial_customer'))

            print("\n------ CHURN RATE CALCULATOR ------")
            print("Customer Lost:", customer_lost)
            print("Initial Customer:", initial_customer)

            if initial_customer <= 0:
                result = "Initial customer must be greater than zero"
                print("Error:", result)

            elif customer_lost < 0:
                result = "Customer lost cannot be negative"
                print("Error:", result)

            else:
                churn = (customer_lost / initial_customer) * 100
                result = f"{churn:.2f}%"

                print("Churn Rate:", result)

            print("-----------------------------------\n")

        except (ValueError, TypeError):
            result = "Please enter valid numbers"
            print("Error:", result)

    return render(request, 'myapp/churn.html', {'result': result})