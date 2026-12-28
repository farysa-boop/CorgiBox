from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.validators import RegexValidator

phone_validator = RegexValidator(
    regex=r'^\+998\d{9}$',
    message='Введите номер в формате +998901234567',
)

CompanyChoices = {
    "Mall": "Торговый центр",
    "University": "Университет",
    "Office": "Офис",
    "BusinessCenter": "Бизнес центр",
    "Else": "другое"
}

HelpChoices = {
    "not_dispensed": "Оплата прошла но автомат не выдал товар",
    "payment_error": "Не могу оплатить: Ошибка QR-оплаты",
    "machine_off": "Аппарат выключен",
    "Else": "Другая проблемма"
}

class Location(models.Model):
    name = models.CharField('Название', max_length=100)
    address = models.CharField('Адрес', max_length=200)
    floor = models.CharField('Этаж', max_length=50, blank=True)
    description = models.TextField('Описание', blank=True)
    photo = models.ImageField('Фото', upload_to='locations/', blank=True, null=True)
    latitude = models.FloatField('Широта', validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.FloatField('Долгота', validators=[MinValueValidator(-180), MaxValueValidator(180)])
    opening_time = models.TimeField('Время открытия', blank=True, null=True)
    closing_time = models.TimeField('Время закрытия', blank=True, null=True)
    is_active = models.BooleanField('Активна', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Локация'
        verbose_name_plural = 'Локации'
        ordering = ['order', 'name']

    def __str__(self):
        return f'{self.name} ({self.floor})' if self.floor else self.name

    

class Help(models.Model):
    what_happened = models.CharField('Что случилось', max_length=150, choices=HelpChoices)
    address = models.ForeignKey(
        Location, 
        null=True, 
        on_delete=models.SET_NULL,
        verbose_name='Автомат'
    )
    phone = models.CharField('номер телефона', max_length=50, validators=[phone_validator])
    date = models.DateTimeField('дата и время', auto_now_add=True)
    comment = models.TextField('Комментарий', blank=True)

    class Meta:
        verbose_name = 'Поддержка'
        verbose_name_plural = 'Поддержки'

    def __str__(self):
        return self.what_happened



class Application(models.Model):
    name = models.CharField('Название', max_length=100)
    address = models.CharField('Адрес', max_length=200)
    company = models.CharField('Тип площадки', max_length=100, choices=CompanyChoices)
    phone = models.CharField('номер телефона', max_length=50, validators=[phone_validator])
    date = models.DateTimeField('дата и время', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-date']

    def __str__(self):
        return f'{self.name} ({self.phone})'



class Donation(models.Model):
    organization = models.CharField('Организация', max_length=100)
    amount = models.DecimalField('Сумма', max_digits=100, decimal_places=2)
    date = models.DateField('Дата')

    class Meta:
        verbose_name = 'Пожертвование'
        verbose_name_plural = 'Пожертвования'
        ordering = ['-date']

    def __str__(self):
        return f'{self.organization} - {self.amount} ({self.date})'


class SiteSettings(models.Model):
    total_machines = models.PositiveIntegerField('Всего автоматов', default=0)
    total_donated = models.PositiveIntegerField('Всего передано (сум)', default=0)
    organizations_supported = models.PositiveIntegerField('Поддержано организаций', default=0)
    last_donation_date = models.DateField('Последнее перечисление', blank=True, null=True)
    donation_percent = models.PositiveIntegerField('Процент с покупки', default=1)

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        return 'Настройки сайта'

