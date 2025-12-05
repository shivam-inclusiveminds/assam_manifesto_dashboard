from django.shortcuts import render
from .models import Submission
from message_sender.services import send_sms_message


def home(request):
    lang = request.GET.get('lang', request.session.get('lang', 'as'))
    request.session['lang'] = lang

    constituencies_list = [
        "1. Gossaigaon (General)", "2. Dotma (ST)", "3. Kokrajhar (ST)", "4. Baokhungri (General)", "5. Parbatjhora (General)",
        "6. Golakganj (General)", "7. Gauripur (General)", "8. Dhubri (General)", "9. Birsing-Jarua (General)", "10. Bilasipara (General)",
        "11. Mankachar (General)", "12. Jaleswar (General)", "13. Goalpara West (ST)", "14. Goalpara East (General)", "15. Dudhnoi (ST)",
        "16. Abhayapuri (General)", "17. Srijangram (General)", "18. Bongaigaon (General)", "19. Sidli Chirang (ST)", "20. Bijni (General)",
        "21. Bhowanipur-Sorbhog (General)", "22. Mandia (General)", "23. Chenga (General)", "24. Barpeta (SC)", "25. Pakabetbari (General)",
        "26. Bajali (General)", "27. Chamaria (General)", "28. Boko-Chaygaon (ST)", "29. Palasbari (General)", "30. Hajo-Sualkuchi (SC)",
        "31. Rangia (General)", "32. Kamalpur (General)", "33. Dispur (General)", "34. Dimoria (SC)", "35. New Guwahati (General)",
        "36. Guwahati Central (General)", "37. Jalukbari (General)", "38. Barkhetry (General)", "39. Nalbari (General)", "40. Tihu (General)",
        "41. Manas (General)", "42. Baksa (ST)", "43. Tamulpur (ST)", "44. Goreswar (General)", "45. Bhergaon (General)",
        "46. Udalguri (ST)", "47. Mazbat (General)", "48. Tangla (General)", "49. Sipajhar (General)", "50. Mangaldai (General)",
        "51. Dalgaon (General)", "52. Jagiroad (SC)", "53. Laharighat (General)", "54. Morigaon (General)", "55. Dhing (General)",
        "56. Rupahihat (General)", "57. Kaliabor (General)", "58. Samaguri (General)", "59. Barhampur (General)", "60. Nagaon-Batadraba (General)",
        "61. Raha (SC)", "62. Binnakandi (General)", "63. Hojai (General)", "64. Lumding (General)", "65. Dhekiajuli (General)",
        "66. Barchalla (General)", "67. Tezpur (General)", "68. Rangapara (General)", "69. Naduar (General)", "70. Biswanath (General)",
        "71. Behali (SC)", "72. Gohpur (General)", "73. Bihpuria (General)", "74. Rongonadi (General)", "75. Nowboicha (SC)",
        "76. Lakhimpur (General)", "77. Dhakuakhana (ST)", "78. Dhemaji (ST)", "79. Sissiborgaon (General)", "80. Jonai (ST)",
        "81. Sadiya (General)", "82. Doomdooma (General)", "83. Margherita (General)", "84. Digboi (General)", "85. Makum (General)",
        "86. Tinsukia (General)", "87. Chabua-Lahowal (General)", "88. Dibrugarh (General)", "89. Khowang (General)", "90. Duliajan (General)",
        "91. Tingkhong (General)", "92. Naharkatia (General)", "93. Sonari (General)", "94. Mahmora (General)", "95. Demow (General)",
        "96. Sibsagar (General)", "97. Nazira (General)", "98. Majuli (ST)", "99. Teok (General)", "100. Jorhat (General)",
        "101. Mariani (General)", "102. Titabor (General)", "103. Golaghat (General)", "104. Dergaon (General)", "105. Bokakhat (General)",
        "106. Khumtai (General)", "107. Sarupathar (General)", "108. Bokajan (ST)", "109. Howraghat (ST)", "110. Diphu (ST)",
        "111. Rongkhang (ST)", "112. Amri (ST)", "113. Haflong (ST)", "114. Lakhipur (General)", "115. Udharbond (General)",
        "116. Katigorah (General)", "117. Borkhola (General)", "118. Silchar (General)", "119. Sonai (General)", "120. Dholai (SC)",
        "121. Hailakandi (General)", "122. Algapur-Katlicherra (General)", "123. Karimganj North (General)", "124. Karimganj South (General)", "125. Patharkandi (General)",
        "126. Ram Krishna Nagar (SC)"
    ]

    translations = {
        'as': {
            'title': "ৰাইজৰ পদূলিত, ৰাইজৰ কংগ্ৰেছ",
            'top_message': "আপোনাৰ প্ৰত্যাশাই আমাৰ চৰকাৰৰ ৰূপৰেখা। আমাৰ চৰকাৰ অহাৰ লগে লগেই আপোনাৰ প্ৰতিটো সপোন বাস্তৱত পৰিণত কৰিম।",
            'what_wants': "অসমে কি বিচাৰে?",
            'footer_slogan': "এখন প্ৰগতিশীল, সৰ্বাংগীণ আৰু উন্নত অসমৰ বাবে",
            'subtitle': "আপোনাৰ আশা আৰু প্ৰত্যাশা",
            'name_lbl': "নাম*",
            'phone_lbl': "মবাইল নম্বৰ*",
            'ac_lbl': "বিধানসভা সমষ্টি*",
            'answer_lbl': "আকাংক্ষা*",
            'question_lbl': "পৰৱৰ্তী চৰকাৰৰ পৰা আপুনি কি বিচাৰে? আপোনাৰ সমস্যা আৰু পৰামৰ্শসমূহ ইয়াত লিখক:",
            'submit_btn': "জমা দিয়ক",
            'success': "এখন প্ৰগতিশীল অসমৰ নিৰ্মাণত সহায় কৰাৰ বাবে আপোনাক ধন্যবাদ!",
            # --- FOOTER KEYWORDS (ASSAMESE) ---
            'f_promise': "প্ৰতিশ্ৰুতি",
            'f_justice': "ন্যায়",
            'f_unity': "একতা",
            'f_development': "উন্নয়ন",
            'f_integrity': "সততা"
        },
        'en': {
            'title': "Raijor Podulit, Raijor Congress - Congress at people's doorstep",
            'top_message': "Your expectations are the blueprint of our government. As soon as our government comes, we will turn every one of your dreams into reality.",
            'what_wants': "What does Assam want?",
            'footer_slogan': "For a Progressive, Inclusive and Developed Assam",
            'subtitle': "Your Aspiration",
            'name_lbl': "Name*",
            'phone_lbl': "Phone No*",
            'ac_lbl': "Assembly Constituency*",
            'answer_lbl': "Aspiration*",
            'question_lbl': "What do you expect from the next government? Please write your aspirations, issues, or suggestions below:",
            'submit_btn': "Submit",
            'success': "Thank you for helping build a progressive Assam!",
            # --- FOOTER KEYWORDS (ENGLISH) ---
            'f_promise': "PROMISE",
            'f_justice': "JUSTICE",
            'f_unity': "UNITY",
            'f_development': "DEVELOPMENT",
            'f_integrity': "INTEGRITY"
        }
    }
    t = translations[lang]

    success = False
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        assembly_constituency = request.POST.get('assembly_constituency')
        answer = request.POST.get('answer')
        
        Submission.objects.create(
            name=name,
            phone=phone,
            assembly_constituency=assembly_constituency,
            question=t['question_lbl'],
            answer=answer
        )

        send_sms_message(phone, name, lang)
        success = True

    return render(request, 'index.html', {
    't': t, 
    'current_lang': lang, 
    'success': success, 
    'constituencies': constituencies_list  })