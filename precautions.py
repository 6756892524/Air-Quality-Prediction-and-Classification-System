"""
Health Precautions and AQI Information Engine
Provides health guidance based on air quality conditions
"""

import logging
from typing import Dict, List, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AQICategory:
    """AQI Category Definitions"""
    
    CATEGORIES = {
        0: {'name': 'Good', 'range': '0-50', 'color': '#00E400', 'color_name': 'Green'},
        1: {'name': 'Satisfactory', 'range': '51-100', 'color': '#FFFF00', 'color_name': 'Light Green'},
        2: {'name': 'Moderate', 'range': '101-200', 'color': '#FF7E00', 'color_name': 'Yellow'},
        3: {'name': 'Poor', 'range': '201-300', 'color': '#FF0000', 'color_name': 'Orange'},
        4: {'name': 'Very Poor', 'range': '301-400', 'color': '#8B0000', 'color_name': 'Red'},
        5: {'name': 'Severe', 'range': '401+', 'color': '#4B0000', 'color_name': 'Dark Red'}
    }
    
    @staticmethod
    def get_category_name(category_id: int) -> str:
        """Get category name from ID"""
        return AQICategory.CATEGORIES.get(category_id, {}).get('name', 'Unknown')
    
    @staticmethod
    def get_category_color(category_id: int) -> str:
        """Get category color code"""
        return AQICategory.CATEGORIES.get(category_id, {}).get('color', '#CCCCCC')
    
    @staticmethod
    def get_category_info(category_id: int) -> Dict:
        """Get complete category information"""
        return AQICategory.CATEGORIES.get(category_id, {})


class HealthPrecautionsEngine:
    """Generate health precautions based on air quality"""
    
    PRECAUTIONS = {
        0: {  # Good
            'level': 'Good',
            'main_message': 'Air quality is satisfactory.',
            'precautions': [],
            'general_info': 'No precautions needed. Enjoy outdoor activities.'
        },
        1: {  # Satisfactory
            'level': 'Satisfactory',
            'main_message': 'Air quality is acceptable.',
            'precautions': [
                '👴 Sensitive groups should limit outdoor activities',
                '🏃 Reduce intense outdoor exercise'
            ],
            'general_info': 'Outdoor activities are generally acceptable, but sensitive groups should be cautious.'
        },
        2: {  # Moderate
            'level': 'Moderate',
            'main_message': 'Air quality is moderate.',
            'precautions': [
                '📍 Limit outdoor activities',
                '👶 Keep children indoors for prolonged periods',
                '👵 Elderly people should reduce outdoor exposure',
                '🏃 Avoid strenuous outdoor exercise'
            ],
            'general_info': 'Reduce outdoor activities, especially for vulnerable populations.'
        },
        3: {  # Poor
            'level': 'Poor',
            'main_message': 'Air quality is poor.',
            'precautions': [
                '😷 Wear N95/N99 masks when going outside',
                '🚫 Minimize outdoor exposure',
                '👶 Keep children and elderly indoors',
                '🏠 Keep windows and doors closed',
                '🚗 Avoid outdoor exercise',
                '🌬️ Use air purifier indoors'
            ],
            'general_info': 'Avoid outdoor activities. Wear protective masks if you must go outside.'
        },
        4: {  # Very Poor
            'level': 'Very Poor',
            'main_message': 'Air quality is very poor.',
            'precautions': [
                '🏠 Stay indoors as much as possible',
                '😷 Wear N95/N99 masks (mandatory if outside)',
                '🪟 Keep all windows closed',
                '❌ Avoid all outdoor activities',
                '🌬️ Use air purifier with HEPA filter',
                '⚠️ Limit travel and outdoor exposure',
                '🏥 Monitor respiratory symptoms'
            ],
            'general_info': 'Avoid going outside. Use air purifiers and wear masks if outdoor exposure is unavoidable.'
        },
        5: {  # Severe
            'level': 'Severe',
            'main_message': 'Air quality is severe - Health alert.',
            'precautions': [
                '🏠 STAY INDOORS COMPLETELY',
                '😷 N95/N99 masks MANDATORY if outside',
                '🪟 Seal all windows and doors',
                '❌ NO outdoor activities allowed',
                '🌬️ Run air purifier continuously',
                '📵 Cancel all outdoor plans',
                '🏥 Monitor health constantly',
                '👨‍⚕️ Seek medical help if experiencing respiratory distress'
            ],
            'general_info': 'This is a health emergency. Avoid going outside completely. Use air purifiers and masks constantly.'
        }
    }
    
    @staticmethod
    def get_precautions(category_id: int) -> Dict:
        """Get precautions for a category"""
        return HealthPrecautionsEngine.PRECAUTIONS.get(
            category_id,
            HealthPrecautionsEngine.PRECAUTIONS[0]
        )
    
    @staticmethod
    def get_precautions_text(category_id: int) -> str:
        """Get precautions as formatted text"""
        precautions = HealthPrecautionsEngine.get_precautions(category_id)
        text = f"{precautions['main_message']}\n\n"
        
        if precautions['precautions']:
            for precaution in precautions['precautions']:
                text += f"• {precaution}\n"
        else:
            text += "No specific precautions needed.\n"
        
        text += f"\n{precautions['general_info']}"
        return text
    
    @staticmethod
    def should_show_alert(aqi: float) -> bool:
        """Determine if alert should be shown"""
        return aqi > 300
    
    @staticmethod
    def get_alert_level(aqi: float) -> str:
        """Get alert level for high AQI"""
        if aqi > 400:
            return 'CRITICAL'
        elif aqi > 300:
            return 'HIGH'
        else:
            return 'NORMAL'


class QuickHealthTips:
    """Quick health tips for different categories"""
    
    TIPS = {
        0: [
            "🌳 Perfect day for outdoor activities",
            "🚴 Go for a bike ride or walk",
            "⛹️ Play sports outside"
        ],
        1: [
            "🏃 Most people can exercise outdoors",
            "😷 Sensitive groups should limit exposure",
            "👶 Children can play outside"
        ],
        2: [
            "⚠️ Reduce outdoor time",
            "😤 People with asthma should be careful",
            "⚡ Avoid intense outdoor exercise"
        ],
        3: [
            "😷 Wear a mask if going outside",
            "🏠 Prefer indoor activities",
            "🚫 No outdoor exercise"
        ],
        4: [
            "🚨 Avoid going outside",
            "😷 Wear N95 mask if you must go out",
            "🌬️ Use air purifier at home"
        ],
        5: [
            "🆘 STAY INSIDE",
            "😷 N95 mask mandatory outside",
            "🏥 Seek medical help if unwell"
        ]
    }
    
    @staticmethod
    def get_tips(category_id: int) -> List[str]:
        """Get quick tips for a category"""
        return QuickHealthTips.TIPS.get(category_id, QuickHealthTips.TIPS[0])


class PollutantHealthEffects:
    """Health effects of individual pollutants"""
    
    EFFECTS = {
        'PM2.5': {
            'name': 'Fine Particulate Matter',
            'health_effects': [
                'Respiratory diseases',
                'Heart disease',
                'Asthma aggravation',
                'Premature death in people with lung disease'
            ],
            'safe_level': 35,
            'unit': 'µg/m³'
        },
        'PM10': {
            'name': 'Coarse Particulate Matter',
            'health_effects': [
                'Coughing',
                'Difficulty breathing',
                'Aggravated asthma',
                'Decreased lung function'
            ],
            'safe_level': 150,
            'unit': 'µg/m³'
        },
        'NO2': {
            'name': 'Nitrogen Dioxide',
            'health_effects': [
                'Airway inflammation',
                'Reduced lung function',
                'Asthma symptoms',
                'Increased susceptibility to respiratory infections'
            ],
            'safe_level': 200,
            'unit': 'µg/m³'
        },
        'SO2': {
            'name': 'Sulfur Dioxide',
            'health_effects': [
                'Respiratory symptoms',
                'Bronchoconstriction',
                'Aggravated asthma',
                'Acid reflux'
            ],
            'safe_level': 350,
            'unit': 'µg/m³'
        },
        'CO': {
            'name': 'Carbon Monoxide',
            'health_effects': [
                'Reduced oxygen in blood',
                'Cardiovascular effects',
                'Cognitive impairment',
                'Vision problems'
            ],
            'safe_level': 10,
            'unit': 'mg/m³'
        },
        'Ozone': {
            'name': 'Ground-level Ozone',
            'health_effects': [
                'Respiratory tract irritation',
                'Asthma attacks',
                'Reduced lung function',
                'Cardiovascular issues'
            ],
            'safe_level': 100,
            'unit': 'µg/m³'
        }
    }
    
    @staticmethod
    def get_pollutant_info(pollutant: str) -> Dict:
        """Get health effects for a pollutant"""
        return PollutantHealthEffects.EFFECTS.get(pollutant, {})
    
    @staticmethod
    def is_pollutant_safe(pollutant: str, value: float) -> bool:
        """Check if pollutant value is within safe level"""
        info = PollutantHealthEffects.get_pollutant_info(pollutant)
        if not info:
            return True
        return value <= info.get('safe_level', float('inf'))
    
    @staticmethod
    def get_unsafe_pollutants(pollutants: Dict) -> List[str]:
        """Get list of pollutants exceeding safe levels"""
        unsafe = []
        for pollutant, value in pollutants.items():
            if value is not None and not PollutantHealthEffects.is_pollutant_safe(pollutant, value):
                unsafe.append(pollutant)
        return unsafe
