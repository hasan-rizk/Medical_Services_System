from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework import viewsets
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import Doctor_Seria , Appoint_Seria , Patient_Seria , Pharma_Seria , Order_Seria
from M_S_S.models import Doctor , Appointment , Patient , Pharma , Order , User
from django.contrib.auth import authenticate
import bcrypt
from django.utils import timezone
from datetime import timedelta,datetime
import math

@api_view(['POST'])
def doc_register(request):
    if request.method=='POST':
        try:
            info = request.data
            password = info['password']
            p_bytes = password.encode('utf-8')
            hashed = bcrypt.hashpw(p_bytes,bcrypt.gensalt())
            h_str = hashed.decode('utf-8')
            new_doctor= Doctor(username= info['username'],
                               password= h_str,
                               user_num= info['user_num'],
                               part= info['part'],
                               location= info['location'],
                               address= info['address'])
            new_doctor.save()
            return Response({"message": "data stored succssfully"})
        except:
            return Response({"message": "username is already taken"})
        
@api_view()
@permission_classes([AllowAny])
def doc_login(request):
    u = request.query_params['u']
    p = request.query_params['p']
    p_bytes = p.encode('utf-8')
    try:
        doctor = Doctor.objects.get(username=u)
        hashed = doctor.password.encode('utf-8')
        if bcrypt.checkpw(p_bytes,hashed):
            refresh = RefreshToken.for_user(doctor)
            serialized = Doctor_Seria(doctor)
            return Response({"user": serialized.data,
                             "refresh": str(refresh),
                             "access": str(refresh.access_token)})
        else:
            return Response({"message": "invalid password"})
    except:
        return Response({"message": "invalid username"})



 #@permission_classes([AllowAny])
class Doctor_Viewset(viewsets.ModelViewSet):
    serializer_class = Doctor_Seria
    
    def get_queryset(self):
        doctor = Doctor.objects.all()
        return doctor

    def retrieve(self , request , *args , **kwargs):
        parms = kwargs
        doctors = Doctor.objects.filter(part= parms['pk'])
        serialized = Doctor_Seria(doctors , many= True)
        return Response(serialized.data)

@api_view()
@permission_classes([AllowAny])
def get_doctor(request):
    d = request.query_params['u']
    doctor = Doctor.objects.get(username=d)
    seria = Doctor_Seria(doctor)

    return Response(seria.data)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def appoint_edit(request):
    if request.method=='PATCH':
        data = request.data
        nested_doctor = Doctor.objects.get(username=data["doctor"])
        nested_patient = Patient.objects.get(username=data["patient"])
        appoint_object = Appointment.objects.get(doctor=nested_doctor,patient=nested_patient)
        appoint_object.date = appoint_object.date
        appoint_object.state = data["state"]

        appoint_object.save()
        return Response({"message": "approved successfully"})
    else:
        return Response({"message": "failed process... try with PATCH"})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def appoint_delete(request):
    id = request.query_params['id']
    appt = Appointment.objects.get(id = id)
    appt.delete()
    return Response({"message": "item deleted successfully"})

@api_view()
@permission_classes([IsAuthenticated])
def patient_apps(request):
    p = request.query_params['p']
    nested_patient = Patient.objects.get(username=p)
    s = request.query_params['s']

    now = timezone.now()
    Appointment.objects.filter(date__lt=now).delete()

    appoints = Appointment.objects.filter(patient=nested_patient,state=s)
    serialized = Appoint_Seria(appoints,many=True)
    return Response(serialized.data)

@api_view()
@permission_classes([IsAuthenticated])
def doctor_apps(request):
    d = request.query_params['d']
    nested_doctor = Doctor.objects.get(username=d)
    s = request.query_params['s']

    now = timezone.now()
    Appointment.objects.filter(date__lt=now).delete()

    appoints = Appointment.objects.filter(doctor=nested_doctor,state=s)
    serialized = Appoint_Seria(appoints,many=True)
    return Response(serialized.data)

class Appoint_Viewset(viewsets.ModelViewSet):
    serializer_class = Appoint_Seria
    
    def get_queryset(self):
        appointment = Appointment.objects.all()
        return appointment

@api_view(['POST'])
def pat_register(request):
    if request.method=='POST':
        try:
            info = request.data
            password = info['password']
            p_bytes = password.encode('utf-8')
            hashed = bcrypt.hashpw(p_bytes,bcrypt.gensalt())
            h_str = hashed.decode('utf-8')
            new_patient = Patient(username= info['username'],
                                  password= h_str,
                                  user_num= info['user_num'],
                                  location= info['location']
                                        )
            new_patient.save()
            return Response({"message": "data stored succssfully"})
        except:
            return Response({"message": "username is already taken"})

@api_view()
def pat_login(request):
    u = request.query_params['u']
    p = request.query_params['p']
    p_bytes = p.encode('utf-8')
    try:
        patient = Patient.objects.get(username=u)
        hashed = patient.password.encode('utf-8')
        if bcrypt.checkpw(p_bytes,hashed):
            refresh = RefreshToken.for_user(patient)
            serialized = Patient_Seria(patient)
            return Response({"user": serialized.data,
                             "refresh": str(refresh),
                             "access": str(refresh.access_token)})
        else:
            return Response({"message": "invalid password"})
    except:
        return Response({"message": "invalid username"})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_apps(request):
    if request.method=='POST':
        info = request.data
        nested_doctor = Doctor.objects.get(username=info["doctor"])
        nested_patient = Patient.objects.get(username=info["patient"])
        new_appointment = Appointment(doctor=nested_doctor , patient=nested_patient , date=info["date"])
        new_appointment.save()
        return Response({"message": "appointment registered successfully"})

class Patient_Viewset(viewsets.ModelViewSet):
    serializer_class = Patient_Seria
    
    def get_queryset(self):
        patient = Patient.objects.all()
        return patient

    def retrieve(self , request , *args , **kwargs):
        parms = kwargs
        patient = Patient.objects.filter(username= parms['pk'])
        serialized = Patient_Seria(patient , many= True)
        return Response(serialized.data)

@api_view(['POST'])
def ph_register(request):
    if request.method=='POST':
        try:    
            info = request.data
            password = info['password']
            p_bytes = password.encode('utf-8')
            hashed = bcrypt.hashpw(p_bytes,bcrypt.gensalt())
            h_str = hashed.decode('utf-8')
            new_pharma= Pharma(username= info['username'],
                               password= h_str,
                               user_num= info['user_num'],                                       
                               location= info['location'],
                               address= info['address'])
            new_pharma.save()
            return Response({"message": "data stored succssfully"})
        except:
            return Response({"message": "username is already taken"})

@api_view()
def ph_login(request):
    u = request.query_params['u']
    p = request.query_params['p']
    p_bytes = p.encode('utf-8')
    try:
        pharma = Pharma.objects.get(username=u)
        hashed = pharma.password.encode('utf-8')
        if bcrypt.checkpw(p_bytes,hashed):
            refresh = RefreshToken.for_user(pharma)
            serialized = Pharma_Seria(pharma)
            return Response({"user": serialized.data,
                             "refresh": str(refresh),
                             "access": str(refresh.access_token)})
        else:
            return Response({"message": "invalid password"})
    except:
        return Response({"message": "invalid pharma_name"})

@api_view()
@permission_classes([IsAuthenticated])
def ph_rate(request):
    ph = request.query_params['ph']
    r = float(request.query_params['r'])
    o = request.query_params['o']
    pharma = Pharma.objects.get(username=ph)
    order = Order.objects.get(id=o)
    counter = float(pharma.rate_counter)
    sum = float(pharma.rate_sum)
    rate = float(pharma.rate)
    new_counter = counter + 1
    new_sum = sum + r
    new_rate = (new_sum)/(new_counter)
    pharma.rate = str(new_rate)
    pharma.rate_counter = str(new_counter)
    pharma.rate_sum = str(new_sum)
    order.rated = True
    order.save()
    pharma.save()

    return Response({"message": "pharmacy rated successfuly","rate": new_rate})

class Pharma_Viewset(viewsets.ModelViewSet):
    serializer_class = Pharma_Seria
    
    def get_queryset(self):
        pharma = Pharma.objects.all()
        return pharma

    def retrieve(self , request , *args , **kwargs):
        parms = kwargs
        pharmas = Pharma.objects.filter(username= parms['pk'])
        serialized = Pharma_Seria(pharmas , many= True)
        return Response(serialized.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    if request.method=='POST':
        info = request.data
        nested_pharma = Pharma.objects.get(username=info["pharma"])
        nested_patient = Patient.objects.get(username=info["patient"])
        exp = datetime.strptime(info["date"],"%Y-%m-%d %H:%M:%S.%f")
        exp_time = exp + timedelta(days=2)
        new_order = Order(pharma=nested_pharma , patient=nested_patient , order=info["order"] , start_time=info["date"], end_time=exp_time)
        new_order.save()
        return Response({"message": "the order registered successfully"})

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def order_edit(request):
    if request.method=='PATCH':
        data = request.data
        nested_pharma = Pharma.objects.get(username=data["pharma"])
        nested_patient = Patient.objects.get(username=data["patient"])
        order_object = Order.objects.get(pharma=nested_pharma,patient=nested_patient)
        order_object.order = order_object.order
        order_object.price = data["price"]
        order_object.start_time = timezone.now()
        order_object.end_time = timezone.now() + timedelta(days=1)
        order_object.state = data["state"]

        order_object.save()
        return Response({"message": "order approved successfuly"})
    else:
        return Response({"message": "failed process... try with PATCH"})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def order_delete(request):
    id = request.query_params['id']
    order = Order.objects.get(id = id)
    order.delete()
    return Response({"message": "item deleted successfully"})

@api_view()
@permission_classes([IsAuthenticated])
def patient_ords(request):
    p = request.query_params['p']
    nested_patient = Patient.objects.get(username=p)
    s = request.query_params['s']

    now = timezone.now()
    Order.objects.filter(end_time__lt=now).delete()

    orders = Order.objects.filter(patient=nested_patient,state=s)
    serialized = Order_Seria(orders,many=True)
    return Response(serialized.data)

@api_view()
@permission_classes([IsAuthenticated])
def pharma_ords(request):
    ph = request.query_params['ph']
    nested_pharma = Pharma.objects.get(username=ph)
    s = request.query_params['s']

    now = timezone.now()
    Order.objects.filter(end_time__lt=now).delete()

    orders = Order.objects.filter(pharma=nested_pharma,state=s)
    serialized = Order_Seria(orders,many=True)
    return Response(serialized.data)

class Order_Viewset(viewsets.ModelViewSet):
    serializer_class = Order_Seria
    
    def get_queryset(self):
        order = Order.objects.all()
        return order

@api_view()
@permission_classes([IsAuthenticated])
def doctor_distance(request):
    p = request.query_params['p']
    d = request.query_params['d']

    patient = Patient.objects.get(username=p)
    doctor = Doctor.objects.get(username=d)

    list1 = doctor.location.split(',')
    doc_lat = math.radians(float(list1[0]))
    doc_lon = math.radians(float(list1[1]))

    list2 = patient.location.split(',')
    pat_lat = math.radians(float(list2[0]))
    pat_lon = math.radians(float(list2[1]))

    dlat = doc_lat-pat_lat
    dlon = doc_lon-pat_lon
    a = math.sin(dlat/2)**2+math.cos(doc_lat)*math.cos(pat_lat)*math.sin(dlon/2)**2
    c = 2*math.asin(math.sqrt(a))
    radius_earth = 6371.0
    haversine = radius_earth*c

    return Response({"distance": str(haversine)})
    

@api_view()
@permission_classes([IsAuthenticated])
def pharma_distance(request):
    p = request.query_params['p']
    ph = request.query_params['ph']

    patient = Patient.objects.get(username=p)
    pharma = Pharma.objects.get(username=ph)

    list1 = pharma.location.split(',')
    ph_lat = math.radians(float(list1[0]))
    ph_lon = math.radians(float(list1[1]))

    list2 = patient.location.split(',')
    pat_lat = math.radians(float(list2[0]))
    pat_lon = math.radians(float(list2[1]))

    dlat = ph_lat-pat_lat
    dlon = ph_lon-pat_lon
    a = math.sin(dlat/2)**2+math.cos(ph_lat)*math.cos(pat_lat)*math.sin(dlon/2)**2
    c = 2*math.asin(math.sqrt(a))
    radius_earth = 6371.0
    haversine = radius_earth*c

    return Response({"distance": str(haversine)})

@api_view()
@permission_classes([IsAuthenticated])
def get_access_houres(request):
    d = request.query_params['d']
    str_date = request.query_params['date']
    date = datetime.strptime(str_date,'%Y-%m-%d').date()

    available_slots = []
    start = datetime.combine(date,datetime.min.time()).replace(hour=8)
    end = datetime.combine(date,datetime.min.time()).replace(hour=14)

    current = start
    while current <= end:
        available_slots.append(current)
        current += timedelta(minutes=60)

    doctor = Doctor.objects.get(username=d)
    appoint = Appointment.objects.filter(doctor=doctor,date__date=date)

    for app in appoint:
        time = app.date
        time_only = time.time()
        available_slots = [slot for slot in available_slots if slot.time() != time_only]

    available = [slot.strftime('%H:%M') for slot in available_slots]
    return Response({"available": available})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_doc_profile(request):
    d = request.query_params['d']
    if request.method == 'POST':
        doctor = Doctor.objects.get(username=d)
        seria = Doctor_Seria(doctor,data=request.data,partial=True)
        if seria.is_valid():
            seria.save()
            return Response({"message": "image saved"})
        else:
            return Response({"message": "no image sent"})
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_pat_profile(request):
    p = request.query_params['p']
    if request.method == 'POST':
        patient = Patient.objects.get(username=p)
        seria = Patient_Seria(patient,data=request.data,partial=True)
        if seria.is_valid():
            seria.save()
            return Response({"message": "image saved"})
        else:
            return Response({"message": "no image sent"})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_ph_profile(request):
    ph = request.query_params['ph']
    if request.method == 'POST':
        pharma = Pharma.objects.get(username=ph)
        seria = Pharma_Seria(pharma,data=request.data,partial=True)
        if seria.is_valid():
            seria.save()
            return Response({"message": "image saved"})
        else:
            return Response({"message": "no image sent"})

@api_view()
@permission_classes([IsAuthenticated])
def rated(request):
    o = request.query_params['o']
    order = Order.objects.get(id=o)
    if order.rated :
        return Response({"message": "this order rated the pharma"})
    else:
        return Response({"message": "not rated yet"})