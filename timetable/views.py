from django.shortcuts import render


def timetable(request):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    schedule = [
        ('09:00 - 10:00', [
            ('Web Technology', 'Room 204', 'blue'),
            ('Mathematics', 'Room 105', 'violet'),
            ('Data Structures', 'Room 302', 'green'),
            ('Web Technology', 'Room 204', 'blue'),
            ('Mathematics', 'Room 105', 'violet'),
        ]),
        ('10:00 - 11:00', [
            ('Data Structures', 'Room 302', 'green'),
            ('Web Technology', 'Room 204', 'blue'),
            ('Mathematics', 'Room 105', 'violet'),
            ('Data Structures', 'Room 302', 'green'),
            ('Web Technology', 'Room 204', 'blue'),
        ]),
        ('11:00 - 11:15', [
            ('Short break', '', 'break'),
            ('Short break', '', 'break'),
            ('Short break', '', 'break'),
            ('Short break', '', 'break'),
            ('Short break', '', 'break'),
        ]),
        ('11:15 - 12:15', [
            ('Computer Networks', 'Room 210', 'orange'),
            ('Database Systems', 'Room 108', 'pink'),
            ('Computer Networks', 'Room 210', 'orange'),
            ('Database Systems', 'Room 108', 'pink'),
            ('Computer Networks', 'Room 210', 'orange'),
        ]),
        ('12:15 - 13:15', [
            ('Database Systems', 'Room 108', 'pink'),
            ('Computer Networks', 'Room 210', 'orange'),
            ('Database Systems', 'Room 108', 'pink'),
            ('Computer Networks', 'Room 210', 'orange'),
            ('Database Systems', 'Room 108', 'pink'),
        ]),
        ('13:15 - 14:00', [
            ('Lunch break', '', 'lunch'),
            ('Lunch break', '', 'lunch'),
            ('Lunch break', '', 'lunch'),
            ('Lunch break', '', 'lunch'),
            ('Lunch break', '', 'lunch'),
        ]),
        ('14:00 - 16:00', [
            ('Web Technology Lab', 'Lab 1', 'blue'),
            ('Data Structures Lab', 'Lab 2', 'green'),
            ('Project Hour', 'Lab 3', 'violet'),
            ('Database Lab', 'Lab 4', 'pink'),
            ('Library / Study', 'Central Library', 'neutral'),
        ]),
    ]
    rows = [
        {
            'time': time,
            'slots': [
                {'subject': subject, 'room': room, 'style': style}
                for subject, room, style in slots
            ],
        }
        for time, slots in schedule
    ]
    return render(request, 'timetable/home.html', {
        'days': days,
        'rows': rows,
    })
