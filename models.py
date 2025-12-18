from peewee import SqliteDatabase, Model, FloatField, IntegerField, CharField, DateField

db = SqliteDatabase('weather.db')

class Weather(Model):
    temp = FloatField()
    humidity = IntegerField()
    pressure = IntegerField()
    date = DateField()
    description = CharField(max_length=20)
    icon = CharField(max_length=20)
    city = CharField(max_length=20)
    
    
    class Meta:
        database = db
        db_table = 'weather'
        
        
        
Weather.create_table()        
        