# from rest_framework import serializers
# from .models import Person,Color

# class ColorSerializer(serializers.ModelSerializer):
    
#     class Meta:
#         model = Color
#         fields = ['id','color_name']

# class PeopleSerializer(serializers.ModelSerializer):
#     color = ColorSerializer(read_only=True)
#     color_id = serializers.PrimaryKeyRelatedField(
#         queryset=Color.objects.all(),
#         write_only=True,
#         source='color',
#         allow_null=True
#     )
#     class Meta:#it tells DRF "THE RULES" how to define serializer
#         model =Person
#         exclude=[]#whatever modal field you will enter in this field,that field will not serialized
#         fields='__all__'
    
from rest_framework import serializers
from .models import Person, Color

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = ['color_name','id']  # only need name for nested input/output

class PeopleSerializer(serializers.ModelSerializer):
    color = ColorSerializer()  # writable nested

    class Meta:
        model = Person
        fields = '__all__'

    def create(self, validated_data):
        color_data = validated_data.pop('color', None)
        color_obj = None
        if color_data:
            name = color_data.get('color_name', '').strip()
            color_obj, _ = Color.objects.get_or_create(
                color_name__iexact=name,
                defaults={'color_name': name}
            )
        person = Person.objects.create(color=color_obj, **validated_data)
        return person

    def update(self, instance, validated_data):
        color_data = validated_data.pop('color', None)
        if color_data:
            name = color_data.get('color_name', '').strip()
            color_obj, _ = Color.objects.get_or_create(
                color_name__iexact=name,
                defaults={'color_name': name}
            )
            instance.color = color_obj
        instance.name = validated_data.get('name', instance.name)
        instance.age = validated_data.get('age', instance.age)
        instance.save()
        return instance


# def validate_age(self, value):#here value represents incoming value for input field called age
#     if value < 0 or value > 120:
#         raise serializers.ValidationError("Age must be between 0 and 120.")
#     return value
# if age is input field then validate_age function will be applied as a validator age input field