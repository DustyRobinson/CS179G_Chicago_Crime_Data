CATEGORIES = {
    "geographic_seasonal": {
        "title": "Geographic & Seasonal Crime Patterns",
        "icon": "fa-map-marked-alt",
        "description": "Explore how crime differs across Chicago neighborhoods and seasons.",
        "page_intro": "Explore where crime is concentrated across Chicago, how patterns differ between neighborhoods, and how seasonal changes influence violent and property crime.",
        "questions": [
            {
                "id": "q1",
                "number": "Question 1",
                "title": "Geographic Crime Concentration & Seasonal Spikes",
                "label": "Question 1: Geographic Crime Concentration & Seasonal Spikes",
                "summary": "Explore which Chicago community areas experience the highest concentrations of violent and property crime, and compare seasonal patterns between summer and winter.",
                "tags": ["Neighborhoods", "Seasonality", "Crime Types"],
                "headline": "Enter headline for Question 1 tables here",
                "tables": ["q1_seasonal_crime"],
                "analysis": "Enter condensed analysis for Question 1 here"
            },
            {
                "id": "q7",
                "number": "Question 7",
                "title": "Homicide Concentration & Chicago's 'Chiraq' Reputation",
                "label": "Question 7: Homicide Concentration & Chicago's 'Chiraq' Reputation",
                "summary": "Examine where homicides are concentrated across Chicago and how the geographic distribution of these incidents contributes to the city's public reputation.",
                "tags": ["Homicides", "Geographic Concentration", "Community Areas"],
                "headline": "Enter headline for Question 7 tables here",
                "tables": [
                        "q7_homicides_by_area",
                        "q7_homicides_by_year",
                        "q7_top_10_communities_2001_2013",
                        "q7_original_top_10_homicides_2014_2026",
                    ],
                "analysis": "Enter condensed analysis for Question 7 here"
            }
        ]
    },
    "policing_policy": {
        "title": "Policing, Arrest Rates & Policy Shifts",
        "icon": "fa-balance-scale",
        "description": "Examine arrest rates across offense types and changes in policing over time.",
        "page_intro": "Investigate why certain offenses result in vastly different arrest rates and how major policy changes and public accountability events reshaped policing outcomes.",
        "questions": [
            {
                "id": "q2",
                "number": "Question 2",
                "title": "Clearance Disparities (Proactive vs. Reactive & Domestic)",
                "label": "Question 2: Clearance Disparities (Proactive vs. Reactive & Domestic)",
                "summary": "Compare arrest rates across proactive offenses, reactive property crimes, and domestic incidents to uncover structural clearance gaps.",
                "tags": ["Arrest Rates", "Clearance Gaps", "Domestic Incidents"],
                "headline": "Enter headline for Question 2 tables here",
                "tables": ["q2_arrest_overall", "q2_arrest_location", "q2_arrest_domestic"],
                "analysis": "Enter condensed analysis for Question 2 here"
            },
            {
                "id": "q5",
                "number": "Question 5",
                "title": "2020 Cannabis Legalization & Resource Reallocation",
                "label": "Question 5: 2020 Cannabis Legalization & Resource Reallocation",
                "summary": "Analyze how the January 2020 legalization of recreational cannabis impacted narcotics arrests and whether clearance rates shifted for violent or property crimes.",
                "tags": ["Cannabis Policy", "Narcotics", "Resource Allocation"],
                "headline": "Enter headline for Question 5 tables here",
                "tables": ["q5_cannabis_narcotics", "q5_cannabis_property", "q5_cannabis_violent"],
                "analysis": "Enter condensed analysis for Question 5 here"
            },
            {
                "id": "q6",
                "number": "Question 6",
                "title": "Dashcam Footage Release & The 2016 Violence Surge",
                "label": "Question 6: Dashcam Footage Release & The 2016 Violence Surge",
                "summary": "Track monthly crime volumes and arrest rate drops following the late-2015 Laquan McDonald dashcam footage release and into the 2016 violence surge.",
                "tags": ["2016 Surge", "Policing Shifts", "Monthly Trends"],
                "headline": "Enter headline for Question 6 tables here",
                "tables": ["q6_2016_crime_volume", "q6_2016_arrest_rates", "q6_monthly_transition"],
                "analysis": "Enter condensed analysis for Question 6 here"
            }
        ]
    },
    "major_2020_events": {
        "title": "Major 2020 Events: Lockdowns & Civil Unrest",
        "icon": "fa-calendar-alt",
        "description": "Investigate crime patterns before, during, and after major events in 2020.",
        "page_intro": "Examine how unprecedented disruptions in 2020, including stay-at-home orders and the May civil unrest altered where and how crimes occurred across the city.",
        "questions": [
            {
                "id": "q3",
                "number": "Question 3",
                "title": "Pandemic Lockdown Disruptions (Domestic vs. Street Violence)",
                "label": "Question 3: Pandemic Lockdown Disruptions (Domestic vs. Street Violence)",
                "summary": "Evaluate how COVID-19 stay-at-home orders shifted violent incidents between residential domestic settings and public streets.",
                "tags": ["COVID-19 Lockdowns", "Domestic Violence", "Street Crime"],
                "headline": "Enter headline for Question 3 tables here",
                "tables": ["q3_covid_violent_crime"],
                "analysis": "Enter condensed analysis for Question 3 here"
            },
            {
                "id": "q4",
                "number": "Question 4",
                "title": "May 2020 Civil Unrest (Commercial Corridors vs. Neighborhoods)",
                "label": "Question 4: May 2020 Civil Unrest (Commercial Corridors vs. Neighborhoods)",
                "summary": "Measure spikes in property offenses and changes in arrest clearance rates during the May 2020 civil unrest across commercial corridors and residential areas.",
                "tags": ["May 2020 Unrest", "Property Crime", "Commercial Corridors"],
                "headline": "Enter headline for Question 4 tables here",
                "tables": ["q4_unrest_property_jump", "q4_unrest_arrest_rate"],
                "analysis": "Enter condensed analysis for Question 4 here"
            }
        ]
    },
    "public_transit": {
        "title": "Public Transportation & Political Era Trends",
        "icon": "fa-subway",
        "description": "Explore crime on public transportation and trends across different political periods.",
        "page_intro": "Investigate safety across Chicago's CTA bus and rail network and evaluate long-term transit crime shifts across different political eras.",
        "questions": [
            {
                "id": "q8",
                "number": "Question 8",
                "title": "Crime Types & Locations Across Public Transportation",
                "label": "Question 8: Crime Types & Locations Across Public Transportation",
                "summary": "Identify which offenses occur most frequently across CTA platforms, trains, and buses compared to citywide street-level patterns.",
                "tags": ["CTA Transit", "Location Types", "Offense Breakdown"],
                "headline": "Enter headline for Question 8 tables here",
                "tables": ["q8_homicides_by_year",
                           "q8_top_10_communities_2001_2013",
                           "q8_original_top_10_homicides_2014_2026"],
                "analysis": "Enter condensed analysis for Question 8 here"
            },
            {
                "id": "q9",
                "number": "Question 9",
                "title": "Public Transportation Crime Across Presidential Terms",
                "label": "Question 9: Public Transportation Crime Across Presidential Terms",
                "summary": "Compare multi-year transit crime trajectories and arrest rates across changing national political administrations from 2001 to present.",
                "tags": ["Transit Trends", "Multi-Year Eras", "Historical Timeline"],
                "headline": "Enter headline for Question 9 tables here",
                "tables": [],
                "analysis": "Enter condensed analysis for Question 9 here"
            }
        ]
    },
    "missing_data": {
        "title": "Dataset Integrity & Missing Geolocation Patterns",
        "icon": "fa-search-location",
        "description": "Examine missing records, incomplete location data, and potential limitations in the dataset.",
        "page_intro": "Audit data completeness across all 8.66 million records to uncover systematic gaps in administrative boundaries and geographic coordinates.",
        "questions": [
            {
                "id": "q10",
                "number": "Question 10",
                "title": "Overall Trends in Missing Administrative & Block Data",
                "label": "Question 10: Overall Trends in Missing Administrative & Block Data",
                "summary": "Track how missing ward, community area, and block-level fields are distributed across records and historical reporting years.",
                "tags": ["Data Completeness", "Administrative Fields", "Audit"],
                "headline": "Over 85.0% of all incomplete incident reports have missing Ward or Community Area information, despite having partially-redacted Block data. \
                    Additionally, around 86.0% of incomplete incident reports have both partially-redacted Block information AND specific Geolocational data (X/Y Coordinates or Latitude/Longitude)—defeating the purpose of obscuring Block data. \
                    Together, our findings suggest that the overwhelming redaction of Ward and Community Area information is NOT for preserving privacy.",
                "tables": [
                    "q10_blocks_missing_ward_or_community",
                    "q10_blocks_with_ward_and_community",
                    "q10_unknown_terminal_blocks",
                    "q10_blocks_with_xy",
                    "q10_block_locations",
                    ],
                "analysis": "This is unlike the entries that DON’T have missing Ward or Community Area Data—in which a ward/Community Area simply doesn’t exist (in the case of 0000X N/S/E/W Unknown Ave), or the Block is completely contained within one ward (in the case of 033XX W Fillmore St). \n\n \
                    Around 86.0% of entries have both partially-redacted Block information AND X/Y Coordinates or Latitude/Longitude Locations. While accurate only to the block that the incident occurred on, providing exact Geolocational information defeats the purpose of not providing exact Block information—as one can use the Latitude/Longitude to guess the correct final digits of the incident’s Block"
            },
            {
                "id": "q11",
                "number": "Question 11",
                "title": "Co-Occurrence of Missing Attributes per Record",
                "label": "Question 11: Co-Occurrence of Missing Attributes per Record",
                "summary": "Examine how often multiple geolocation and administrative attributes are missing simultaneously within individual crime reports.",
                "tags": ["Null Patterns", "Schema Integrity", "Record Audit"],
                "headline": "Geolocational attributes (X Coordinate, Y Coordinate, Latitude, Longitude, and Location) tend to be missing together.",
                "tables": ["q10_missing_attribute_distribution"],
                "analysis": "Enter condensed analysis for Question 11 here"
            },
            {
                "id": "q12",
                "number": "Question 12",
                "title": "Crime Types Associated with Missing Geolocational Data",
                "label": "Question 12: Crime Types Associated with Missing Geolocational Data",
                "summary": "Identify which specific offense types and incident descriptions disproportionately lack latitude, longitude, or community area coordinates.",
                "tags": ["Missing Coordinates", "Offense Bias", "Geolocation"],
                "headline": "Enter headline for Question 12 tables here",
                "tables": ["q12_missing_geo_by_crime", "q12_missing_geo_by_description"],
                "analysis": "Enter condensed analysis for Question 12 here"
            }
        ]
    }
}