from pathlib import Path
path = Path('gui.py')
content = path.read_bytes()
old1 = b'("\xef\xbf\xbd Cleaning & Maintenance", self.show_schedule, \'schedule_manager\'),'
new1 = b'("\xf0\x9f\xa7\xb9 Cleaning & Maintenance", self.show_schedule, \'schedule_manager\'),'
old2 = b'("\xef\xbf\xbd\xf0\x9f\xa5\x97 Nutrition", self.show_nutrition, \'nutrition_database\'),'
new2 = b'("\xf0\x9f\xa5\x97 Nutrition", self.show_nutrition, \'nutrition_database\'),'
updated = content.replace(old1, new1).replace(old2, new2)
if updated == content:
    print('no changes applied')
else:
    path.write_bytes(updated)
    print('patched', content != updated)
