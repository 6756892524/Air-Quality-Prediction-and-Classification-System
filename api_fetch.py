"""
Real-time Air Quality API Integration
Fetches real-time air pollution data from OpenWeather API
"""

import requests
import logging
from typing import Dict, Optional, Tuple
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AirQualityAPIfetcher:
    """Fetch real-time air quality data from external APIs"""
    
    # OpenWeather Air Pollution API endpoints
    OPENWEATHER_AIR_POLLUTION_URL = "https://api.openweathermap.org/data/2.5/air_quality"
    
    # Pollutant mapping for different APIs
    POLLUTANT_MAPPING = {
        'PM2.5': 'pm2_5',
        'PM10': 'pm10',
        'NO2': 'no2',
        'SO2': 'so2',
        'CO': 'co',
        'Ozone': 'o3'
    }
    
    def __init__(self, api_key: str = None):
        """
        Initialize API fetcher
        
        Args:
            api_key: OpenWeather API key (if None, will use environment variable)
        """
        self.api_key = api_key or self._get_api_key()
        self.timeout = 5
        self.features = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'Ozone']
    
    def _get_api_key(self) -> str:
        """Get API key from environment"""
        import os
        api_key = os.getenv('OPENWEATHER_API_KEY')
        if not api_key:
            logger.warning("API key not found. Set OPENWEATHER_API_KEY environment variable.")
        return api_key
    
    def fetch_air_quality(self, lat: float, lon: float) -> Optional[Dict]:
        """
        Fetch air quality data for given coordinates
        
        Args:
            lat: Latitude
            lon: Longitude
        
        Returns:
            Dictionary with pollutant values or None if failed
        """
        if not self.api_key:
            logger.error("API key not configured")
            return None
        
        try:
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key
            }
            
            response = requests.get(
                self.OPENWEATHER_AIR_POLLUTION_URL,
                params=params,
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                pollutants = self._extract_pollutants(data)
                logger.info(f"Successfully fetched data for ({lat}, {lon})")
                return pollutants
            elif response.status_code == 401:
                logger.error("Invalid API key")
                return None
            elif response.status_code == 429:
                logger.error("API rate limit exceeded")
                return None
            else:
                logger.error(f"API error: {response.status_code}")
                return None
                
        except requests.exceptions.ConnectionError:
            logger.error("Connection error: No internet connection")
            return None
        except requests.exceptions.Timeout:
            logger.error("API request timeout")
            return None
        except Exception as e:
            logger.error(f"Error fetching air quality data: {str(e)}")
            return None
    
    def _extract_pollutants(self, api_response: Dict) -> Dict:
        """
        Extract and validate pollutants from API response
        
        Args:
            api_response: Response from OpenWeather API
        
        Returns:
            Dictionary with validated pollutant values
        """
        pollutants = {}
        
        try:
            components = api_response.get('components', {})
            
            for feature, api_key in self.POLLUTANT_MAPPING.items():
                value = components.get(api_key)
                
                if value is None:
                    logger.warning(f"Missing value for {feature}")
                    pollutants[feature] = None
                elif value < 0:
                    logger.warning(f"Negative value for {feature}: {value}, setting to 0")
                    pollutants[feature] = 0
                else:
                    pollutants[feature] = float(value)
            
            return pollutants
            
        except Exception as e:
            logger.error(f"Error extracting pollutants: {str(e)}")
            return {feature: None for feature in self.features}
    
    def validate_pollutant_values(self, pollutants: Dict) -> Tuple[bool, str]:
        """
        Validate fetched pollutant values
        
        Args:
            pollutants: Dictionary with pollutant values
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        missing_count = sum(1 for v in pollutants.values() if v is None)
        
        if missing_count == len(self.features):
            return False, "All pollutant values are missing"
        
        if missing_count > len(self.features) / 2:
            return False, f"Too many missing values ({missing_count}/{len(self.features)})"
        
        for feature, value in pollutants.items():
            if value is not None and not isinstance(value, (int, float)):
                return False, f"Invalid type for {feature}"
        
        return True, ""
    
    def get_sample_data_delhi(self) -> Dict:
        """
        Get sample data for Delhi when API is unavailable
        Used as fallback for testing
        """
        return {
            'PM2.5': 150.5,
            'PM10': 200.3,
            'NO2': 85.2,
            'SO2': 15.4,
            'CO': 1.8,
            'Ozone': 45.6
        }
    
    def get_sample_data_good(self) -> Dict:
        """Get sample good air quality data"""
        return {
            'PM2.5': 15.5,
            'PM10': 25.3,
            'NO2': 25.2,
            'SO2': 5.4,
            'CO': 0.5,
            'Ozone': 25.6
        }
    
    def get_sample_data_severe(self) -> Dict:
        """Get sample severe air quality data"""
        return {
            'PM2.5': 450.5,
            'PM10': 500.3,
            'NO2': 200.2,
            'SO2': 80.4,
            'CO': 5.8,
            'Ozone': 150.6
        }


class LocationPresets:
    """Predefined locations with coordinates"""
    
    LOCATIONS = {
        'Delhi': (28.7041, 77.1025),
        'Mumbai': (19.0760, 72.8777),
        'Bangalore': (12.9716, 77.5946),
        'Kolkata': (22.5726, 88.3639),
        'Hyderabad': (17.3850, 78.4867),
        'Chennai': (13.0827, 80.2707),
    }
    
    @staticmethod
    def get_coordinates(location: str) -> Optional[Tuple[float, float]]:
        """Get coordinates for a location"""
        return LocationPresets.LOCATIONS.get(location)
    
    @staticmethod
    def get_all_locations() -> list:
        """Get list of all available locations"""
        return list(LocationPresets.LOCATIONS.keys())
