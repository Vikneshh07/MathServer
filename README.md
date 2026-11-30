# Ex.03 Design a Website for Server Side Processing
## Date: 30/11/2026

## AIM:
To create a web page to calculate Churn Rate using server-side scripts.

## FORMULA:
Churn Rate = (CustLost / InitCust) * 100
<br> InitCust --> Initial Customers Count
<br> CustLost --> Customers Lost Count

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Create a HTML file to implement form based input and output.


### Step 5:
Create python programs for views and urls to perform server side processing.

### Step 6:
Receive input values from the form using request.POST.get().

### Step 7:
Calculate the Result using the given formula.

### Step 8:
Display the calculated result in the server console.

### Step 9:
Render the result to the HTML template.

### Step 10:
Publish the website in Localhost.

## PROGRAM:

```
churn.html

<!DOCTYPE html>
<html>
<head>
    <title>Churn Rate Calculator</title>
</head>

<body>

    <h1>Viknesh A</h1>

    <h1>26011070</h1>

    <h2>CHURN RATE CALCULATOR</h2>

    <form method="POST">
        {% csrf_token %}

        <label>customer lost</label>
        <input type="number" name="customer_lost"
               step="any" required>

        <br><br>

        <label>initial customer</label>
        <input type="number" name="initial_customer"
               step="any" required>

        <br><br>

        <button type="submit">calculate</button>

        <br><br>

        <label>Churn Rate</label>
        <input type="text" value="{{ result }}" readonly>

    </form>

</body>
</html>
```
```
views.py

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
```
```
calz/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('myapp.urls')),
]

```

```
myapp/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.churn_rate, name='churn_rate'),
]
```



## OUTPUT - SERVER SIDE:

![alt text](<Screenshot 2026-11-30 221501.png>)

## OUTPUT - WEBPAGE:

![alt text](<Screenshot 2026-11-30 221825.png>)

## RESULT:
The the web page to calculate Churn Rate using server-side scripts is created successfully.
