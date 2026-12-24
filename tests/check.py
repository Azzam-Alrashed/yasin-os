"""Checks the orders that the OS prints for its screen: known words, enough values, numbers inside the 882 x 756 picture."""
import sys

COLOURS = set('أسود أبيض رمادي داكن فحمي أزرق سماوي فيروزي أخضر فاتح أصفر ذهبي برتقالي أحمر وردي بنفسجي بني رملي ذهب ليلي عاجي برونزي'.split())
#         order: (how many numbers, does a colour follow, do words follow)
ORDERS = {'امسح': (0, True, False), 'مربع': (4, True, False), 'دائرة': (3, True, False), 'خط': (5, True, False), 'مؤشر': (2, False, False), 'مهلة': (1, False, False),
          'نص': (3, True, True), 'وسط': (3, True, True), 'يسار': (3, True, True), 'عنوان': (3, True, True), 'اطبع': (3, True, True), 'صوت': (0, False, True)}

pictures = [p for p in open(sys.argv[1], encoding='utf-8').read().replace('\n', '؛').split('|') if p.strip('؛ ')]
for number, picture in enumerate(pictures, 1):
    for order in filter(None, (o.strip() for o in picture.split('؛'))):
        name, *words = order.split(' ')
        where = f'picture {number}: {order}'
        if name in ('تلاشي', 'لمعة'):
            continue
        if name == 'مجسم':
            assert len([int(w) for w in words]) == 4 + 72, f'wrong 3D picture, {where}'
            continue
        if name in ('شكل', 'مضلع'):
            points = [int(w) for w in words[1:]]
            assert words[0] in COLOURS and len(points) >= 6 and len(points) % 2 == 0 and all(0 <= p <= 882 for p in points), f'wrong shape, {where}'
            continue
        assert name in ORDERS, f'unknown order, {where}'
        count, colour, text = ORDERS[name]
        values = [int(w) for w in words[:count]]                       # int() reads Arabic digits too
        assert len(values) == count, f'too few numbers, {where}'
        assert not colour or words[count] in COLOURS, f'unknown colour, {where}'
        assert not text or ' '.join(words[count + colour:]).strip(), f'no words, {where}'
        if name in ('مربع', 'نص', 'وسط', 'يسار', 'عنوان', 'اطبع', 'مؤشر'):
            assert 0 <= values[0] <= 882 and 0 <= values[1] <= 756, f'outside the screen, {where}'
        if name == 'مربع':
            assert values[0] + values[2] <= 882 and values[1] + values[3] <= 756, f'outside the screen, {where}'
assert len(pictures) > 5, 'almost nothing was drawn'
print(f'{len(pictures)} pictures, all orders are right')
