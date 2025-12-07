from django.urls import include , re_path as url
from .views import doc_register,doc_login,appoint_edit,patient_apps,doctor_apps,patient_ords,pharma_ords,appoint_delete
from .views import pat_register,pat_login,ph_register,ph_login,ph_rate,create_apps,create_order,order_edit,order_delete , get_doctor , rated
from .views import doctor_distance,pharma_distance,get_access_houres
from rest_framework.routers import DefaultRouter
from .views import Doctor_Viewset , Appoint_Viewset , Patient_Viewset , Pharma_Viewset , Order_Viewset , upload_doc_profile , upload_pat_profile , upload_ph_profile
from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register('doctor' , Doctor_Viewset , basename='doctor')
router.register('appointment' , Appoint_Viewset , basename='appointment')
router.register('patient' , Patient_Viewset , basename='patient')
router.register('pharma' , Pharma_Viewset , basename='pharma')
router.register('order' , Order_Viewset , basename='order')

urlpatterns = [
    url('doc_register',doc_register),          #POST(username,password,part,location,adderss)
    url('doc_login',doc_login),                #GET with params?u&p
    url('', include(router.urls)),
    url('create_apps',create_apps),            #POST(doctor.username,patient.username)
    url('appoint_edit',appoint_edit),          #PATCH(doctor.username,patient.username,date,state)
    url('appoint_delete',appoint_delete),      #DELETE with params?id
    url('patient_apps',patient_apps),          #GET with params?p&s
    url('doctor_apps',doctor_apps),            #GET with params?d&s
    url('pat_register',pat_register),          #POST(username,password,location)
    url('pat_login',pat_login),                #GET with params?u&p
    url('ph_register',ph_register),            #POST(pharma_name,password,location,address)
    url('ph_login',ph_login),                  #GET with params?u&p
    url('ph_rate',ph_rate),                    #GET with params?ph&r&o
    url('create_order',create_order),          #POST(pharma_name,patient.username,order)
    url('order_edit',order_edit),              #PATCH(pharma_name,patient.username,order,state)
    url('order_delete',order_delete),          #DELETE with params?id
    url('patient_ords',patient_ords),          #GET with params?p&s
    url('pharma_ords',pharma_ords),            #GET with params?ph&s
    url('doctor_distance',doctor_distance),    #GET with params?p&d
    url('pharma_distance',pharma_distance),    #GET with params?p&ph
    url('get_access_houres',get_access_houres),#GET with params?d&date
    url('upload_doc_profile',upload_doc_profile),#POST(image)
    url('upload_pat_profile',upload_pat_profile),#POST(image)
    url('upload_ph_profile',upload_ph_profile),#POST(image)
    url('get_doctor',get_doctor),              #GET with params?u
    url('rated',rated),                        #GET with params?o
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
