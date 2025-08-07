from rest_framework import serializers
from customapiapp.models import flight_info

class Flight_info_Serializer(serializers.ModelSerializer):
    class Meta:
        model = flight_info
        fields = ['flight_id','name','starting_from','destination','strat_time','end_time','ticke_price', 'no_of_passenger','flight_type']
        
