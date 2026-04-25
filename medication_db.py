"""
Medication database with bilingual info (English & Tamil).
Each entry contains: uses, side_effects, precautions — in both languages.
"""

MEDICATIONS = {
    "ibuprofen": {
        "name": "Ibuprofen",
        "uses": {
            "en": "Relieves pain, reduces fever, and treats inflammation. Commonly used for headaches, muscle aches, arthritis, menstrual cramps, and minor injuries.",
            "ta": "வலியை குறைக்கிறது, காய்ச்சலை தணிக்கிறது மற்றும் வீக்கத்தை சரிசெய்கிறது. தலைவலி, தசை வலி, மூட்டுவலி, மாதவிடாய் வலி மற்றும் சிறிய காயங்களுக்கு பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Stomach upset or pain", "Nausea or vomiting", "Dizziness or headache", "Increased risk of bleeding", "Heartburn"],
            "ta": ["வயிற்று அசௌகரியம் அல்லது வலி", "குமட்டல் அல்லது வாந்தி", "தலைசுற்றல் அல்லது தலைவலி", "இரத்தப்போக்கு அபாயம் அதிகரிக்கும்", "நெஞ்செரிச்சல்"]
        },
        "precautions": {
            "en": ["Take with food or milk to reduce stomach irritation", "Avoid if you have kidney disease, stomach ulcers, or heart problems", "Do not use with other NSAIDs (e.g., aspirin, naproxen)", "Consult a doctor if pregnant, especially after 20 weeks", "Not recommended for children under 6 months without medical advice"],
            "ta": ["வயிற்று எரிச்சலை குறைக்க உணவு அல்லது பாலுடன் எடுக்கவும்", "சிறுநீரக நோய், வயிற்று புண் அல்லது இதய பிரச்சனை இருந்தால் தவிர்க்கவும்", "மற்ற NSAIDகளுடன் (ஆஸ்பிரின், நாப்ராக்சன்) சேர்த்து பயன்படுத்தாதீர்கள்", "கர்ப்பமாக இருந்தால், குறிப்பாக 20 வாரங்களுக்கு பிறகு மருத்துவரை அணுகவும்", "6 மாதத்திற்கு குறைவான குழந்தைகளுக்கு மருத்துவ ஆலோசனை இல்லாமல் பரிந்துரைக்கப்படவில்லை"]
        }
    },
    "paracetamol": {
        "name": "Paracetamol (Acetaminophen)",
        "uses": {
            "en": "Relieves mild to moderate pain and reduces fever. Used for headaches, toothaches, colds, and flu symptoms.",
            "ta": "லேசான முதல் மிதமான வலியை குறைக்கிறது மற்றும் காய்ச்சலை தணிக்கிறது. தலைவலி, பல்வலி, சளி மற்றும் காய்ச்சல் அறிகுறிகளுக்கு பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Rarely causes side effects at normal doses", "Skin rash (uncommon)", "Liver damage if overdosed"],
            "ta": ["சாதாரண அளவில் பக்க விளைவுகள் அரிதாகவே ஏற்படும்", "தோல் தடிப்பு (அரிதாக)", "அதிக அளவு எடுத்தால் கல்லீரல் பாதிப்பு"]
        },
        "precautions": {
            "en": ["Do not exceed the recommended dose", "Avoid alcohol while taking this medication", "Use with caution if you have liver or kidney disease", "Check other medications for paracetamol to avoid double-dosing", "Consult a doctor before use during pregnancy"],
            "ta": ["பரிந்துரைக்கப்பட்ட அளவை மீறாதீர்கள்", "இந்த மருந்து எடுக்கும்போது மது அருந்தாதீர்கள்", "கல்லீரல் அல்லது சிறுநீரக நோய் இருந்தால் கவனமாக பயன்படுத்தவும்", "இரட்டை அளவை தவிர்க்க மற்ற மருந்துகளில் பாராசிட்டமால் உள்ளதா என சரிபார்க்கவும்", "கர்ப்ப காலத்தில் பயன்படுத்துவதற்கு முன் மருத்துவரை அணுகவும்"]
        }
    },
    "amoxicillin": {
        "name": "Amoxicillin",
        "uses": {
            "en": "An antibiotic used to treat bacterial infections including ear infections, throat infections, urinary tract infections, and pneumonia.",
            "ta": "காது தொற்று, தொண்டை தொற்று, சிறுநீர் பாதை தொற்று மற்றும் நிமோனியா உள்ளிட்ட பாக்டீரியா தொற்றுகளுக்கு பயன்படும் நுண்ணுயிர் எதிர்ப்பி."
        },
        "side_effects": {
            "en": ["Diarrhea", "Stomach upset or nausea", "Skin rash", "Allergic reactions (in rare cases)", "Headache"],
            "ta": ["வயிற்றுப்போக்கு", "வயிற்று அசௌகரியம் அல்லது குமட்டல்", "தோல் தடிப்பு", "ஒவ்வாமை எதிர்வினை (அரிதாக)", "தலைவலி"]
        },
        "precautions": {
            "en": ["Complete the full course even if you feel better", "Inform your doctor of any penicillin allergy", "Not effective against viral infections like colds or flu", "May reduce effectiveness of oral contraceptives", "Consult a doctor if pregnant or breastfeeding"],
            "ta": ["நலம் பெற்றாலும் முழு மருந்து கோர்ஸை முடிக்கவும்", "பென்சிலின் ஒவ்வாமை இருந்தால் மருத்துவரிடம் தெரிவிக்கவும்", "சளி அல்லது காய்ச்சல் போன்ற வைரஸ் தொற்றுகளுக்கு பயனில்லை", "வாய்வழி கருத்தடை மாத்திரைகளின் செயல்திறனை குறைக்கலாம்", "கர்ப்பமாக அல்லது தாய்ப்பால் கொடுக்கும்போது மருத்துவரை அணுகவும்"]
        }
    },
    "metformin": {
        "name": "Metformin",
        "uses": {
            "en": "Used to manage type 2 diabetes by lowering blood sugar levels. Also used in polycystic ovary syndrome (PCOS) treatment.",
            "ta": "இரத்த சர்க்கரை அளவை குறைத்து டைப் 2 நீரிழிவு நோயை கட்டுப்படுத்த பயன்படுகிறது. பாலிசிஸ்டிக் ஓவரி சிண்ட்ரோம் (PCOS) சிகிச்சையிலும் பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Nausea or vomiting", "Diarrhea or stomach upset", "Loss of appetite", "Metallic taste in mouth", "Rarely: lactic acidosis (serious)"],
            "ta": ["குமட்டல் அல்லது வாந்தி", "வயிற்றுப்போக்கு அல்லது வயிற்று அசௌகரியம்", "பசியின்மை", "வாயில் உலோக சுவை", "அரிதாக: லாக்டிக் அசிடோசிஸ் (தீவிரமானது)"]
        },
        "precautions": {
            "en": ["Take with meals to reduce stomach side effects", "Avoid alcohol as it increases risk of lactic acidosis", "Not suitable for people with kidney or liver disease", "Inform your doctor before any surgery or imaging with contrast dye", "Monitor blood sugar levels regularly"],
            "ta": ["வயிற்று பக்க விளைவுகளை குறைக்க உணவுடன் எடுக்கவும்", "லாக்டிக் அசிடோசிஸ் அபாயத்தை அதிகரிக்கும் மதுவை தவிர்க்கவும்", "சிறுநீரக அல்லது கல்லீரல் நோயாளிகளுக்கு ஏற்றதல்ல", "அறுவை சிகிச்சை அல்லது கான்ட்ராஸ்ட் டை பயன்படுத்தும் சோதனைக்கு முன் மருத்துவரிடம் தெரிவிக்கவும்", "இரத்த சர்க்கரை அளவை தொடர்ந்து கண்காணிக்கவும்"]
        }
    },
    "atorvastatin": {
        "name": "Atorvastatin",
        "uses": {
            "en": "Lowers cholesterol and triglycerides in the blood. Reduces the risk of heart attack, stroke, and heart disease.",
            "ta": "இரத்தத்தில் கொலஸ்ட்ரால் மற்றும் ட்ரைகிளிசரைடுகளை குறைக்கிறது. மாரடைப்பு, பக்கவாதம் மற்றும் இதய நோய் அபாயத்தை குறைக்கிறது."
        },
        "side_effects": {
            "en": ["Muscle pain or weakness", "Headache", "Nausea or diarrhea", "Joint pain", "Rarely: liver problems or severe muscle breakdown"],
            "ta": ["தசை வலி அல்லது பலவீனம்", "தலைவலி", "குமட்டல் அல்லது வயிற்றுப்போக்கு", "மூட்டு வலி", "அரிதாக: கல்லீரல் பிரச்சனை அல்லது தீவிர தசை சிதைவு"]
        },
        "precautions": {
            "en": ["Avoid grapefruit juice as it can increase drug levels", "Report unexplained muscle pain or weakness immediately", "Not recommended during pregnancy or breastfeeding", "Avoid excessive alcohol consumption", "Regular liver function tests may be needed"],
            "ta": ["மருந்தின் அளவை அதிகரிக்கும் திராட்சைப்பழ சாறு தவிர்க்கவும்", "விளக்கமில்லாத தசை வலி அல்லது பலவீனத்தை உடனடியாக தெரிவிக்கவும்", "கர்ப்ப காலம் அல்லது தாய்ப்பால் கொடுக்கும்போது பரிந்துரைக்கப்படவில்லை", "அதிகப்படியான மது அருந்துவதை தவிர்க்கவும்", "தொடர்ந்து கல்லீரல் செயல்பாடு சோதனை தேவைப்படலாம்"]
        }
    },
    "omeprazole": {
        "name": "Omeprazole",
        "uses": {
            "en": "Reduces stomach acid. Used to treat heartburn, acid reflux (GERD), stomach ulcers, and Zollinger-Ellison syndrome.",
            "ta": "வயிற்று அமிலத்தை குறைக்கிறது. நெஞ்செரிச்சல், அமில ரிஃப்ளக்ஸ் (GERD), வயிற்று புண் மற்றும் ஜோலிங்கர்-எல்லிசன் நோய்க்கு பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Headache", "Nausea or diarrhea", "Stomach pain", "Constipation", "Long-term use may reduce magnesium and vitamin B12 levels"],
            "ta": ["தலைவலி", "குமட்டல் அல்லது வயிற்றுப்போக்கு", "வயிற்று வலி", "மலச்சிக்கல்", "நீண்டகால பயன்பாடு மெக்னீசியம் மற்றும் வைட்டமின் B12 அளவை குறைக்கலாம்"]
        },
        "precautions": {
            "en": ["Take 30–60 minutes before a meal for best effect", "Not intended for immediate heartburn relief", "Long-term use should be monitored by a doctor", "May interact with clopidogrel and methotrexate", "Consult a doctor if symptoms persist after 2 weeks"],
            "ta": ["சிறந்த விளைவுக்கு உணவுக்கு 30–60 நிமிடங்கள் முன் எடுக்கவும்", "உடனடி நெஞ்செரிச்சல் நிவாரணத்திற்கு நோக்கமில்லை", "நீண்டகால பயன்பாட்டை மருத்துவர் கண்காணிக்க வேண்டும்", "க்ளோபிடோக்ரல் மற்றும் மெத்தோட்ரெக்ஸேட்டுடன் தொடர்பு கொள்ளலாம்", "2 வாரங்களுக்கு பிறகும் அறிகுறிகள் தொடர்ந்தால் மருத்துவரை அணுகவும்"]
        }
    },
    "aspirin": {
        "name": "Aspirin",
        "uses": {
            "en": "Relieves pain, reduces fever, and decreases inflammation. Low-dose aspirin is used to prevent blood clots, heart attacks, and strokes.",
            "ta": "வலியை குறைக்கிறது, காய்ச்சலை தணிக்கிறது மற்றும் வீக்கத்தை குறைக்கிறது. குறைந்த அளவு ஆஸ்பிரின் இரத்த உறைவு, மாரடைப்பு மற்றும் பக்கவாதத்தை தடுக்க பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Stomach irritation or bleeding", "Nausea", "Increased bleeding time", "Ringing in ears (at high doses)", "Allergic reactions in some people"],
            "ta": ["வயிற்று எரிச்சல் அல்லது இரத்தப்போக்கு", "குமட்டல்", "இரத்தப்போக்கு நேரம் அதிகரிக்கும்", "காதில் ஒலி (அதிக அளவில்)", "சிலருக்கு ஒவ்வாமை எதிர்வினை"]
        },
        "precautions": {
            "en": ["Do not give to children under 16 (risk of Reye's syndrome)", "Avoid if you have a bleeding disorder or stomach ulcers", "Take with food to reduce stomach irritation", "Inform your doctor before surgery", "Avoid if allergic to NSAIDs"],
            "ta": ["16 வயதிற்கு குறைவான குழந்தைகளுக்கு கொடுக்காதீர்கள் (ரேய்ஸ் சிண்ட்ரோம் அபாயம்)", "இரத்தப்போக்கு கோளாறு அல்லது வயிற்று புண் இருந்தால் தவிர்க்கவும்", "வயிற்று எரிச்சலை குறைக்க உணவுடன் எடுக்கவும்", "அறுவை சிகிச்சைக்கு முன் மருத்துவரிடம் தெரிவிக்கவும்", "NSAIDகளுக்கு ஒவ்வாமை இருந்தால் தவிர்க்கவும்"]
        }
    },
    "cetirizine": {
        "name": "Cetirizine",
        "uses": {
            "en": "An antihistamine used to relieve allergy symptoms such as hay fever, hives, runny nose, sneezing, and itchy eyes.",
            "ta": "ஹே ஃபீவர், படை நோய், மூக்கு ஒழுகுதல், தும்மல் மற்றும் கண் அரிப்பு போன்ற ஒவ்வாமை அறிகுறிகளை குறைக்கும் ஆன்டிஹிஸ்டமின்."
        },
        "side_effects": {
            "en": ["Drowsiness (less than older antihistamines)", "Dry mouth", "Headache", "Dizziness", "Fatigue"],
            "ta": ["தூக்கம் (பழைய ஆன்டிஹிஸ்டமின்களை விட குறைவு)", "வாய் வறட்சி", "தலைவலி", "தலைசுற்றல்", "சோர்வு"]
        },
        "precautions": {
            "en": ["Avoid driving or operating machinery if drowsy", "Avoid alcohol as it increases drowsiness", "Use with caution in kidney disease", "Consult a doctor before use during pregnancy", "May interact with sedatives or tranquilizers"],
            "ta": ["தூக்கம் வந்தால் வாகனம் ஓட்டுவதை அல்லது இயந்திரம் இயக்குவதை தவிர்க்கவும்", "தூக்கத்தை அதிகரிக்கும் மதுவை தவிர்க்கவும்", "சிறுநீரக நோயில் கவனமாக பயன்படுத்தவும்", "கர்ப்ப காலத்தில் பயன்படுத்துவதற்கு முன் மருத்துவரை அணுகவும்", "தூக்க மருந்துகளுடன் தொடர்பு கொள்ளலாம்"]
        }
    },
    "lisinopril": {
        "name": "Lisinopril",
        "uses": {
            "en": "An ACE inhibitor used to treat high blood pressure (hypertension), heart failure, and to protect kidneys in diabetic patients.",
            "ta": "உயர் இரத்த அழுத்தம், இதய செயலிழப்பு சிகிச்சைக்கும் நீரிழிவு நோயாளிகளின் சிறுநீரகங்களை பாதுகாக்கவும் பயன்படும் ACE தடுப்பான்."
        },
        "side_effects": {
            "en": ["Dry persistent cough", "Dizziness or lightheadedness", "Headache", "Elevated potassium levels", "Rarely: angioedema (swelling of face/throat)"],
            "ta": ["தொடர்ந்த வறட்டு இருமல்", "தலைசுற்றல் அல்லது மயக்கம்", "தலைவலி", "பொட்டாசியம் அளவு அதிகரிக்கும்", "அரிதாக: முகம்/தொண்டை வீக்கம் (ஆஞ்சியோடீமா)"]
        },
        "precautions": {
            "en": ["Do not use during pregnancy — can harm the fetus", "Avoid potassium supplements unless directed by a doctor", "Rise slowly from sitting/lying to avoid dizziness", "Seek immediate help if you experience swelling of face or throat", "Monitor kidney function and potassium levels regularly"],
            "ta": ["கர்ப்ப காலத்தில் பயன்படுத்தாதீர்கள் — கருவுக்கு தீங்கு விளைவிக்கும்", "மருத்துவர் அறிவுறுத்தல் இல்லாமல் பொட்டாசியம் சப்ளிமெண்ட்ஸ் தவிர்க்கவும்", "தலைசுற்றலை தவிர்க்க உட்கார்ந்த/படுத்த நிலையிலிருந்து மெதுவாக எழுங்கள்", "முகம் அல்லது தொண்டை வீக்கம் ஏற்பட்டால் உடனடியாக உதவி நாடவும்", "சிறுநீரக செயல்பாடு மற்றும் பொட்டாசியம் அளவை தொடர்ந்து கண்காணிக்கவும்"]
        }
    },
    "salbutamol": {
        "name": "Salbutamol (Albuterol)",
        "uses": {
            "en": "A bronchodilator used to treat and prevent bronchospasm in asthma, COPD, and other breathing conditions.",
            "ta": "ஆஸ்துமா, COPD மற்றும் பிற சுவாச நிலைகளில் மூச்சுக்குழாய் சுருக்கத்தை சிகிச்சை செய்யவும் தடுக்கவும் பயன்படும் மூச்சுக்குழாய் விரிவாக்கி."
        },
        "side_effects": {
            "en": ["Tremors or shakiness", "Rapid or irregular heartbeat", "Headache", "Nervousness or anxiety", "Low potassium levels with high doses"],
            "ta": ["நடுக்கம் அல்லது அதிர்வு", "வேகமான அல்லது ஒழுங்கற்ற இதயத்துடிப்பு", "தலைவலி", "பதட்டம் அல்லது கவலை", "அதிக அளவில் பொட்டாசியம் குறைவு"]
        },
        "precautions": {
            "en": ["Use only as prescribed — overuse can worsen asthma", "Inform your doctor if you have heart disease or high blood pressure", "Carry your inhaler at all times", "Seek emergency help if symptoms don't improve after use", "Consult a doctor before use during pregnancy"],
            "ta": ["பரிந்துரைக்கப்பட்டபடி மட்டுமே பயன்படுத்தவும் — அதிக பயன்பாடு ஆஸ்துமாவை மோசமாக்கும்", "இதய நோய் அல்லது உயர் இரத்த அழுத்தம் இருந்தால் மருத்துவரிடம் தெரிவிக்கவும்", "எப்போதும் இன்ஹேலரை கையில் வைத்திருங்கள்", "பயன்படுத்திய பிறகும் அறிகுறிகள் மேம்படவில்லை என்றால் அவசர உதவி நாடவும்", "கர்ப்ப காலத்தில் பயன்படுத்துவதற்கு முன் மருத்துவரை அணுகவும்"]
        }
    },

    # ── Type 2 Diabetes Medications ──────────────────────────────────────────

    "glipizide": {
        "name": "Glipizide",
        "category": "Type 2 Diabetes — Sulfonylurea",
        "uses": {
            "en": "Stimulates the pancreas to produce more insulin to lower blood sugar in type 2 diabetes. Used when diet and exercise alone are not enough.",
            "ta": "டைப் 2 நீரிழிவு நோயில் இரத்த சர்க்கரையை குறைக்க கணையத்தை அதிக இன்சுலின் உற்பத்தி செய்ய தூண்டுகிறது. உணவு மற்றும் உடற்பயிற்சி மட்டும் போதாதபோது பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Low blood sugar (hypoglycemia)", "Nausea or stomach upset", "Dizziness", "Weight gain", "Skin sensitivity to sunlight"],
            "ta": ["குறைந்த இரத்த சர்க்கரை (ஹைப்போகிளைசீமியா)", "குமட்டல் அல்லது வயிற்று அசௌகரியம்", "தலைசுற்றல்", "எடை அதிகரிப்பு", "சூரிய ஒளியில் தோல் உணர்திறன்"]
        },
        "precautions": {
            "en": ["Take 30 minutes before meals", "Monitor blood sugar regularly to avoid hypoglycemia", "Avoid skipping meals", "Inform doctor if you have kidney or liver disease", "Avoid alcohol as it can cause severe low blood sugar"],
            "ta": ["உணவுக்கு 30 நிமிடங்கள் முன் எடுக்கவும்", "ஹைப்போகிளைசீமியாவை தவிர்க்க இரத்த சர்க்கரையை தொடர்ந்து கண்காணிக்கவும்", "உணவை தவிர்க்காதீர்கள்", "சிறுநீரக அல்லது கல்லீரல் நோய் இருந்தால் மருத்துவரிடம் தெரிவிக்கவும்", "தீவிர குறைந்த இரத்த சர்க்கரையை ஏற்படுத்தும் மதுவை தவிர்க்கவும்"]
        }
    },
    "sitagliptin": {
        "name": "Sitagliptin (Januvia)",
        "category": "Type 2 Diabetes — DPP-4 Inhibitor",
        "uses": {
            "en": "Helps control blood sugar levels in type 2 diabetes by increasing insulin release and decreasing glucagon after meals. Used alone or with other diabetes medicines.",
            "ta": "உணவுக்கு பிறகு இன்சுலின் வெளியீட்டை அதிகரித்து குளுக்கோகானை குறைத்து டைப் 2 நீரிழிவு நோயில் இரத்த சர்க்கரையை கட்டுப்படுத்துகிறது. தனியாக அல்லது மற்ற நீரிழிவு மருந்துகளுடன் பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Upper respiratory tract infection", "Stuffy or runny nose", "Sore throat", "Headache", "Rarely: pancreatitis or joint pain"],
            "ta": ["மேல் சுவாச பாதை தொற்று", "மூக்கு அடைப்பு அல்லது ஒழுகுதல்", "தொண்டை வலி", "தலைவலி", "அரிதாக: கணைய அழற்சி அல்லது மூட்டு வலி"]
        },
        "precautions": {
            "en": ["Dose adjustment needed for kidney disease", "Stop and seek help if you have severe abdominal pain (possible pancreatitis)", "Not for type 1 diabetes or diabetic ketoacidosis", "Inform doctor of all medications you take", "Monitor kidney function regularly"],
            "ta": ["சிறுநீரக நோயில் அளவு சரிசெய்யப்பட வேண்டும்", "தீவிர வயிற்று வலி இருந்தால் நிறுத்தி உதவி நாடவும் (கணைய அழற்சி சாத்தியம்)", "டைப் 1 நீரிழிவு அல்லது கீட்டோஅசிடோசிஸுக்கு பயன்படாது", "நீங்கள் எடுக்கும் அனைத்து மருந்துகளையும் மருத்துவரிடம் தெரிவிக்கவும்", "சிறுநீரக செயல்பாட்டை தொடர்ந்து கண்காணிக்கவும்"]
        }
    },
    "empagliflozin": {
        "name": "Empagliflozin (Jardiance)",
        "category": "Type 2 Diabetes — SGLT-2 Inhibitor",
        "uses": {
            "en": "Lowers blood sugar by causing the kidneys to remove excess glucose through urine. Also reduces risk of heart attack and stroke in type 2 diabetic patients with heart disease.",
            "ta": "சிறுநீரகங்கள் மூலம் அதிகப்படியான குளுக்கோஸை சிறுநீரில் வெளியேற்றி இரத்த சர்க்கரையை குறைக்கிறது. இதய நோயுள்ள டைப் 2 நீரிழிவு நோயாளிகளில் மாரடைப்பு மற்றும் பக்கவாதம் அபாயத்தையும் குறைக்கிறது."
        },
        "side_effects": {
            "en": ["Urinary tract infections", "Genital yeast infections", "Increased urination", "Low blood pressure", "Rarely: diabetic ketoacidosis"],
            "ta": ["சிறுநீர் பாதை தொற்று", "பிறப்புறுப்பு ஈஸ்ட் தொற்று", "அதிகரித்த சிறுநீர் கழித்தல்", "குறைந்த இரத்த அழுத்தம்", "அரிதாக: நீரிழிவு கீட்டோஅசிடோசிஸ்"]
        },
        "precautions": {
            "en": ["Stay well hydrated to prevent low blood pressure", "Not recommended for type 1 diabetes", "Avoid if you have severe kidney disease", "Stop before major surgery", "Watch for signs of ketoacidosis: nausea, vomiting, stomach pain, confusion"],
            "ta": ["குறைந்த இரத்த அழுத்தத்தை தடுக்க நன்கு நீர் அருந்தவும்", "டைப் 1 நீரிழிவுக்கு பரிந்துரைக்கப்படவில்லை", "தீவிர சிறுநீரக நோய் இருந்தால் தவிர்க்கவும்", "பெரிய அறுவை சிகிச்சைக்கு முன் நிறுத்தவும்", "கீட்டோஅசிடோசிஸ் அறிகுறிகளை கவனிக்கவும்: குமட்டல், வாந்தி, வயிற்று வலி, குழப்பம்"]
        }
    },
    "liraglutide": {
        "name": "Liraglutide (Victoza)",
        "category": "Type 2 Diabetes — GLP-1 Receptor Agonist",
        "uses": {
            "en": "Mimics a natural hormone to stimulate insulin release, reduce glucagon, and slow digestion. Lowers blood sugar, promotes weight loss, and reduces cardiovascular risk in type 2 diabetes.",
            "ta": "இயற்கை ஹார்மோனை பின்பற்றி இன்சுலின் வெளியீட்டை தூண்டி, குளுக்கோகானை குறைத்து, செரிமானத்தை மெதுவாக்குகிறது. டைப் 2 நீரிழிவில் இரத்த சர்க்கரையை குறைத்து, எடை இழப்பை ஊக்குவித்து, இதய அபாயத்தை குறைக்கிறது."
        },
        "side_effects": {
            "en": ["Nausea (especially when starting)", "Vomiting or diarrhea", "Decreased appetite", "Injection site reactions", "Rarely: pancreatitis or thyroid tumors"],
            "ta": ["குமட்டல் (குறிப்பாக தொடங்கும்போது)", "வாந்தி அல்லது வயிற்றுப்போக்கு", "பசியின்மை", "ஊசி போடும் இடத்தில் எதிர்வினை", "அரிதாக: கணைய அழற்சி அல்லது தைராய்டு கட்டிகள்"]
        },
        "precautions": {
            "en": ["Inject under the skin (subcutaneous) — not into a vein", "Do not use if you or family have history of thyroid cancer", "Stop if severe abdominal pain occurs", "Not for type 1 diabetes", "Store unused pens in the refrigerator"],
            "ta": ["தோலுக்கு அடியில் (சப்கியூட்டேனியஸ்) ஊசி போடவும் — நரம்பில் அல்ல", "நீங்கள் அல்லது குடும்பத்தினருக்கு தைராய்டு புற்றுநோய் வரலாறு இருந்தால் பயன்படுத்தாதீர்கள்", "தீவிர வயிற்று வலி ஏற்பட்டால் நிறுத்தவும்", "டைப் 1 நீரிழிவுக்கு பயன்படாது", "பயன்படுத்தாத பேனாக்களை குளிர்சாதன பெட்டியில் வைக்கவும்"]
        }
    },
    "pioglitazone": {
        "name": "Pioglitazone (Actos)",
        "category": "Type 2 Diabetes — Thiazolidinedione",
        "uses": {
            "en": "Improves insulin sensitivity in muscle and fat tissue, helping cells use insulin more effectively to lower blood sugar in type 2 diabetes.",
            "ta": "தசை மற்றும் கொழுப்பு திசுக்களில் இன்சுலின் உணர்திறனை மேம்படுத்தி, டைப் 2 நீரிழிவில் செல்கள் இன்சுலினை மிகவும் திறம்பட பயன்படுத்த உதவுகிறது."
        },
        "side_effects": {
            "en": ["Weight gain", "Fluid retention or swelling", "Headache", "Increased risk of bone fractures (in women)", "Rarely: bladder cancer with long-term use"],
            "ta": ["எடை அதிகரிப்பு", "திரவ தேக்கம் அல்லது வீக்கம்", "தலைவலி", "எலும்பு முறிவு அபாயம் அதிகரிக்கும் (பெண்களில்)", "அரிதாக: நீண்டகால பயன்பாட்டில் சிறுநீர்ப்பை புற்றுநோய்"]
        },
        "precautions": {
            "en": ["Not recommended for heart failure patients", "Report sudden weight gain or swelling immediately", "Not for type 1 diabetes or diabetic ketoacidosis", "Regular liver function monitoring advised", "Avoid if you have active bladder cancer"],
            "ta": ["இதய செயலிழப்பு நோயாளிகளுக்கு பரிந்துரைக்கப்படவில்லை", "திடீர் எடை அதிகரிப்பு அல்லது வீக்கத்தை உடனடியாக தெரிவிக்கவும்", "டைப் 1 நீரிழிவு அல்லது கீட்டோஅசிடோசிஸுக்கு பயன்படாது", "தொடர்ந்து கல்லீரல் செயல்பாடு கண்காணிப்பு அறிவுறுத்தப்படுகிறது", "சிறுநீர்ப்பை புற்றுநோய் இருந்தால் தவிர்க்கவும்"]
        }
    },
    "glibenclamide": {
        "name": "Glibenclamide (Glyburide)",
        "category": "Type 2 Diabetes — Sulfonylurea",
        "uses": {
            "en": "Stimulates the pancreas to release more insulin to control blood sugar in type 2 diabetes. One of the oldest and most widely used diabetes medications.",
            "ta": "டைப் 2 நீரிழிவில் இரத்த சர்க்கரையை கட்டுப்படுத்த கணையத்தை அதிக இன்சுலின் வெளியிட தூண்டுகிறது. மிகவும் பழமையான மற்றும் பரவலாக பயன்படுத்தப்படும் நீரிழிவு மருந்துகளில் ஒன்று."
        },
        "side_effects": {
            "en": ["Low blood sugar (hypoglycemia)", "Weight gain", "Nausea or stomach fullness", "Skin rash or itching", "Sensitivity to sunlight"],
            "ta": ["குறைந்த இரத்த சர்க்கரை (ஹைப்போகிளைசீமியா)", "எடை அதிகரிப்பு", "குமட்டல் அல்லது வயிறு நிறைந்த உணர்வு", "தோல் தடிப்பு அல்லது அரிப்பு", "சூரிய ஒளி உணர்திறன்"]
        },
        "precautions": {
            "en": ["Take with breakfast or first main meal", "Avoid skipping meals — risk of severe hypoglycemia", "Use with caution in elderly patients", "Avoid in severe kidney or liver disease", "Carry glucose tablets or sweets in case of low blood sugar"],
            "ta": ["காலை உணவு அல்லது முதல் முக்கிய உணவுடன் எடுக்கவும்", "உணவை தவிர்க்காதீர்கள் — தீவிர ஹைப்போகிளைசீமியா அபாயம்", "வயதான நோயாளிகளில் கவனமாக பயன்படுத்தவும்", "தீவிர சிறுநீரக அல்லது கல்லீரல் நோயில் தவிர்க்கவும்", "குறைந்த இரத்த சர்க்கரை ஏற்பட்டால் குளுக்கோஸ் மாத்திரைகள் அல்லது இனிப்புகளை கையில் வைத்திருங்கள்"]
        }
    },
    "dapagliflozin": {
        "name": "Dapagliflozin (Farxiga)",
        "category": "Type 2 Diabetes — SGLT-2 Inhibitor",
        "uses": {
            "en": "Lowers blood sugar by blocking glucose reabsorption in the kidneys, causing excess sugar to be excreted in urine. Also used for heart failure and chronic kidney disease.",
            "ta": "சிறுநீரகங்களில் குளுக்கோஸ் மறுகிரகிப்பை தடுத்து அதிகப்படியான சர்க்கரையை சிறுநீரில் வெளியேற்றி இரத்த சர்க்கரையை குறைக்கிறது. இதய செயலிழப்பு மற்றும் நாள்பட்ட சிறுநீரக நோய்க்கும் பயன்படுகிறது."
        },
        "side_effects": {
            "en": ["Genital yeast infections", "Urinary tract infections", "Increased urination", "Back pain", "Rarely: Fournier's gangrene (serious genital infection)"],
            "ta": ["பிறப்புறுப்பு ஈஸ்ட் தொற்று", "சிறுநீர் பாதை தொற்று", "அதிகரித்த சிறுநீர் கழித்தல்", "முதுகு வலி", "அரிதாக: ஃபோர்னியர் கேங்கிரீன் (தீவிர பிறப்புறுப்பு தொற்று)"]
        },
        "precautions": {
            "en": ["Maintain good genital hygiene to prevent infections", "Stay hydrated", "Not for type 1 diabetes", "Avoid if eGFR is below 45 mL/min", "Stop before major surgery or prolonged fasting"],
            "ta": ["தொற்றுகளை தடுக்க நல்ல பிறப்புறுப்பு சுகாதாரம் பராமரிக்கவும்", "நன்கு நீர் அருந்தவும்", "டைப் 1 நீரிழிவுக்கு பயன்படாது", "eGFR 45 mL/min க்கு கீழே இருந்தால் தவிர்க்கவும்", "பெரிய அறுவை சிகிச்சை அல்லது நீண்ட உண்ணாவிரதத்திற்கு முன் நிறுத்தவும்"]
        }
    },
    "insulin_glargine": {
        "name": "Insulin Glargine (Lantus)",
        "category": "Type 2 Diabetes — Long-acting Insulin",
        "uses": {
            "en": "A long-acting insulin used to control blood sugar levels throughout the day and night in type 2 (and type 1) diabetes. Usually injected once daily.",
            "ta": "டைப் 2 (மற்றும் டைப் 1) நீரிழிவில் பகல் மற்றும் இரவு முழுவதும் இரத்த சர்க்கரை அளவை கட்டுப்படுத்த பயன்படும் நீண்ட-செயல்படும் இன்சுலின். பொதுவாக தினமும் ஒரு முறை ஊசி போடப்படுகிறது."
        },
        "side_effects": {
            "en": ["Low blood sugar (hypoglycemia)", "Weight gain", "Injection site reactions (redness, swelling)", "Lipodystrophy (fat changes at injection site)", "Rarely: severe allergic reaction"],
            "ta": ["குறைந்த இரத்த சர்க்கரை (ஹைப்போகிளைசீமியா)", "எடை அதிகரிப்பு", "ஊசி போடும் இடத்தில் எதிர்வினை (சிவப்பு, வீக்கம்)", "லிப்போடிஸ்ட்ரோஃபி (ஊசி இடத்தில் கொழுப்பு மாற்றங்கள்)", "அரிதாக: தீவிர ஒவ்வாமை எதிர்வினை"]
        },
        "precautions": {
            "en": ["Inject at the same time each day", "Rotate injection sites to prevent skin changes", "Never mix with other insulins in the same syringe", "Store unopened vials in the refrigerator", "Always carry fast-acting sugar (glucose gel, juice) for hypoglycemia"],
            "ta": ["ஒவ்வொரு நாளும் ஒரே நேரத்தில் ஊசி போடவும்", "தோல் மாற்றங்களை தடுக்க ஊசி இடங்களை மாற்றவும்", "ஒரே சிரிஞ்சில் மற்ற இன்சுலின்களுடன் கலக்காதீர்கள்", "திறக்காத வயல்களை குளிர்சாதன பெட்டியில் வைக்கவும்", "ஹைப்போகிளைசீமியாவுக்கு எப்போதும் விரைவாக செயல்படும் சர்க்கரை (குளுக்கோஸ் ஜெல், ஜூஸ்) கையில் வைத்திருங்கள்"]
        }
    },
    "vildagliptin": {
        "name": "Vildagliptin (Galvus)",
        "category": "Type 2 Diabetes — DPP-4 Inhibitor",
        "uses": {
            "en": "Controls blood sugar in type 2 diabetes by inhibiting the DPP-4 enzyme, which increases insulin secretion and reduces glucagon levels after meals.",
            "ta": "DPP-4 என்சைமை தடுத்து உணவுக்கு பிறகு இன்சுலின் சுரப்பை அதிகரித்து குளுக்கோகான் அளவை குறைத்து டைப் 2 நீரிழிவில் இரத்த சர்க்கரையை கட்டுப்படுத்துகிறது."
        },
        "side_effects": {
            "en": ["Dizziness", "Headache", "Nausea", "Swelling in hands or feet", "Rarely: liver enzyme elevation or pancreatitis"],
            "ta": ["தலைசுற்றல்", "தலைவலி", "குமட்டல்", "கை அல்லது கால்களில் வீக்கம்", "அரிதாக: கல்லீரல் என்சைம் உயர்வு அல்லது கணைய அழற்சி"]
        },
        "precautions": {
            "en": ["Liver function tests required before and during treatment", "Not recommended for severe kidney or liver disease", "Stop if jaundice or signs of liver problems appear", "Not for type 1 diabetes", "Inform doctor of all other medications"],
            "ta": ["சிகிச்சைக்கு முன் மற்றும் போது கல்லீரல் செயல்பாடு சோதனை தேவை", "தீவிர சிறுநீரக அல்லது கல்லீரல் நோய்க்கு பரிந்துரைக்கப்படவில்லை", "மஞ்சள் காமாலை அல்லது கல்லீரல் பிரச்சனை அறிகுறிகள் தோன்றினால் நிறுத்தவும்", "டைப் 1 நீரிழிவுக்கு பயன்படாது", "மற்ற அனைத்து மருந்துகளையும் மருத்துவரிடம் தெரிவிக்கவும்"]
        }
    }
}


def search_medication(query: str) -> dict | None:
    """Search for a medication by name (case-insensitive, partial match supported)."""
    query = query.strip().lower()
    if not query:
        return None

    if query in MEDICATIONS:
        return MEDICATIONS[query]

    for key, data in MEDICATIONS.items():
        if query in key or query in data["name"].lower():
            return data

    return None


def get_all_names() -> list[str]:
    return [data["name"] for data in MEDICATIONS.values()]
