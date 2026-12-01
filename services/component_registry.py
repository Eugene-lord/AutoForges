"""
Единый реестр типов компонентов.
Единственный источник правды для маппинга component_type → модель SQLAlchemy.
"""
from models import (Engine, Transmission, Differential, Suspension,
                    Brake, Cooling, Electronics, ECU, Turbo, Intercooler,
                    Exhaust, ElectricMotor, Battery, Inverter)

COMPONENT_MODELS = {
    'engine': Engine,
    'transmission': Transmission,
    'differential': Differential,
    'suspension': Suspension,
    'brakes': Brake,
    'cooling': Cooling,
    'electronics': Electronics,
    'ecu': ECU,
    'turbo': Turbo,
    'intercooler': Intercooler,
    'exhaust': Exhaust,
}

ELECTRIC_COMPONENT_MODELS = {
    'electric_motor': ElectricMotor,
    'battery': Battery,
    'inverter': Inverter,
}

ALL_COMPONENT_MODELS = {**COMPONENT_MODELS, **ELECTRIC_COMPONENT_MODELS}

COMPONENT_LABELS = {
    'engine': 'Двигатель',
    'transmission': 'КПП',
    'differential': 'Редуктор',
    'suspension': 'Подвеска',
    'brakes': 'Тормоза',
    'cooling': 'Охлаждение',
    'electronics': 'Электроника',
    'ecu': 'ЭБУ',
    'turbo': 'Турбина',
    'intercooler': 'Интеркулер',
    'exhaust': 'Выхлоп',
    'electric_motor': 'Электромотор',
    'battery': 'Батарея',
    'inverter': 'Инвертор',
}

ICE_COMPONENT_TYPES = list(COMPONENT_MODELS.keys())
ELECTRIC_COMPONENT_TYPES = list(ELECTRIC_COMPONENT_MODELS.keys())