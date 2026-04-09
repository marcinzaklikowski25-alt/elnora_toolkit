"""Cleaning and maintenance scheduling module."""

from datetime import datetime, timedelta
from .utils import load_json, save_json

SCHEDULE_FILE = 'data/schedules.json'
FREQUENCIES = ['daily', 'weekly', 'monthly', 'yearly']
SCHEDULE_TYPES = ['cleaning', 'maintenance']

DEFAULT_SCHEDULE = {
    'cleaning': {freq: [] for freq in FREQUENCIES},
    'maintenance': {freq: [] for freq in FREQUENCIES}
}


def load_schedules():
    """Load schedules from file, ensuring expected structure."""
    data = load_json(SCHEDULE_FILE)
    if not isinstance(data, dict):
        data = DEFAULT_SCHEDULE.copy()

    schedules = {}
    for schedule_type in SCHEDULE_TYPES:
        schedules[schedule_type] = {}
        schedule_section = data.get(schedule_type, {}) if isinstance(data, dict) else {}
        for frequency in FREQUENCIES:
            section_list = schedule_section.get(frequency, [])
            schedules[schedule_type][frequency] = section_list if isinstance(section_list, list) else []
    return schedules


def save_schedules(schedules):
    """Save schedules back to JSON file."""
    save_json(SCHEDULE_FILE, schedules)


def _next_task_id(schedules):
    """Generate next available task ID."""
    max_id = 0
    for schedule_type in SCHEDULE_TYPES:
        for frequency in FREQUENCIES:
            for task in schedules.get(schedule_type, {}).get(frequency, []):
                max_id = max(max_id, task.get('id', 0))
    return max_id + 1


def _compute_next_due(last_done, frequency):
    """Compute next due date based on frequency."""
    if not last_done:
        return datetime.now().strftime('%Y-%m-%d')

    try:
        base = datetime.fromisoformat(last_done)
    except ValueError:
        base = datetime.now()

    if frequency == 'daily':
        next_due = base + timedelta(days=1)
    elif frequency == 'weekly':
        next_due = base + timedelta(weeks=1)
    elif frequency == 'monthly':
        next_due = base + timedelta(days=30)
    elif frequency == 'yearly':
        next_due = base + timedelta(days=365)
    else:
        next_due = base + timedelta(days=1)

    return next_due.strftime('%Y-%m-%d')


def find_task_by_id(schedules, task_id):
    """Find a schedule task by its ID."""
    for schedule_type in SCHEDULE_TYPES:
        for frequency in FREQUENCIES:
            for task in schedules.get(schedule_type, {}).get(frequency, []):
                if task.get('id') == task_id:
                    return task, schedule_type, frequency
    return None, None, None


def add_task(schedule_type, frequency, task_name, area='', notes='', next_due=None):
    """Add a new task to the schedule."""
    schedules = load_schedules()
    if schedule_type not in SCHEDULE_TYPES or frequency not in FREQUENCIES:
        raise ValueError('Invalid schedule type or frequency.')

    next_due = next_due or datetime.now().strftime('%Y-%m-%d')
    task = {
        'id': _next_task_id(schedules),
        'task': task_name,
        'area': area,
        'frequency': frequency,
        'notes': notes,
        'active': True,
        'last_done': None,
        'next_due': next_due,
        'created_at': datetime.now().isoformat()
    }
    schedules[schedule_type][frequency].append(task)
    save_schedules(schedules)
    return task


def edit_task(task_id, task_name=None, area=None, frequency=None, notes=None, active=None, next_due=None):
    """Edit an existing schedule task."""
    schedules = load_schedules()
    task, schedule_type, old_frequency = find_task_by_id(schedules, task_id)
    if not task:
        return False

    if task_name is not None:
        task['task'] = task_name
    if area is not None:
        task['area'] = area
    if notes is not None:
        task['notes'] = notes
    if active is not None:
        task['active'] = active
    if next_due is not None:
        task['next_due'] = next_due
    if frequency and frequency != old_frequency and frequency in FREQUENCIES:
        schedules[schedule_type][old_frequency].remove(task)
        task['frequency'] = frequency
        schedules[schedule_type][frequency].append(task)

    save_schedules(schedules)
    return True


def remove_task(task_id):
    """Remove a task from the schedule."""
    schedules = load_schedules()
    task, schedule_type, frequency = find_task_by_id(schedules, task_id)
    if not task:
        return False
    schedules[schedule_type][frequency] = [t for t in schedules[schedule_type][frequency] if t.get('id') != task_id]
    save_schedules(schedules)
    return True


def mark_task_done(task_id, note=''):
    """Mark a schedule task as completed and compute the next due date."""
    schedules = load_schedules()
    task, schedule_type, frequency = find_task_by_id(schedules, task_id)
    if not task:
        return False
    now = datetime.now().isoformat()
    task['last_done'] = now
    task['next_due'] = _compute_next_due(now, frequency)
    if note:
        task['notes'] = f"{task.get('notes', '')} {note}".strip()
    save_schedules(schedules)
    return True


def get_due_tasks(date_str=None):
    """Return tasks due on or before a date."""
    schedules = load_schedules()
    today = datetime.now().date() if not date_str else datetime.fromisoformat(date_str).date()
    due = []
    for schedule_type in SCHEDULE_TYPES:
        for frequency in FREQUENCIES:
            for task in schedules[schedule_type][frequency]:
                if not task.get('active', True):
                    continue
                try:
                    due_date = datetime.fromisoformat(task.get('next_due', today.isoformat())).date()
                except ValueError:
                    due_date = today
                if due_date <= today:
                    due.append({
                        'id': task['id'],
                        'schedule_type': schedule_type,
                        'frequency': frequency,
                        'task': task['task'],
                        'area': task.get('area', ''),
                        'next_due': task.get('next_due'),
                        'last_done': task.get('last_done'),
                        'notes': task.get('notes', '')
                    })
    return due


def format_checklist(schedule_type='cleaning', frequency=None, due_only=False):
    """Build a checklist text for a schedule category."""
    schedules = load_schedules()
    if schedule_type not in SCHEDULE_TYPES:
        raise ValueError('Invalid schedule type.')

    lines = [f"{schedule_type.title()} Checklist", f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", '']
    task_list = []
    for freq in FREQUENCIES:
        if frequency and freq != frequency:
            continue
        freq_tasks = schedules[schedule_type].get(freq, [])
        if not freq_tasks:
            continue
        lines.append(f"{freq.title()} Tasks:")
        for task in freq_tasks:
            if due_only and task.get('next_due'):
                try:
                    next_due_date = datetime.fromisoformat(task['next_due']).date()
                except ValueError:
                    next_due_date = datetime.now().date()
                if next_due_date > datetime.now().date():
                    continue
            lines.append(f"- [{task.get('id')}]: {task.get('task')} | Area: {task.get('area', 'General')} | Due: {task.get('next_due', '')}")
            if task.get('notes'):
                lines.append(f"  Notes: {task.get('notes')}")
        lines.append('')
    if len(lines) == 3:
        lines.append('No tasks found.')
    return '\n'.join(lines)


def print_checklist(schedule_type='cleaning', frequency=None, due_only=False, output_path=None):
    """Print or save the checklist text."""
    content = format_checklist(schedule_type, frequency, due_only)
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as file:
            file.write(content)
        return output_path
    print(content)
    return None


def view_schedule():
    """Print all schedules in the console."""
    schedules = load_schedules()
    print('\nCleaning & Maintenance Schedule')
    print('-' * 60)
    for schedule_type in SCHEDULE_TYPES:
        print(f"\n{schedule_type.title()}")
        for frequency in FREQUENCIES:
            print(f"  {frequency.title()}:\n")
            for task in schedules[schedule_type][frequency]:
                print(f"    ID {task['id']}: {task['task']} | Area: {task.get('area', 'General')} | Due: {task.get('next_due', 'N/A')} | Active: {task.get('active', True)}")
                if task.get('notes'):
                    print(f"      Notes: {task['notes']}")
    print('-' * 60)


def menu():
    """Menu for cleaning and maintenance schedule management."""
    while True:
        print('\nCleaning & Maintenance Schedule')
        print('1. View Schedule')
        print('2. Add Task')
        print('3. Edit Task')
        print('4. Remove Task')
        print('5. Mark Task Done')
        print('6. Print Checklist')
        print('7. Show Due Today')
        print('8. Back')

        choice = input('Select: ').strip()
        if choice == '1':
            view_schedule()
        elif choice == '2':
            schedule_type = input('Type (cleaning/maintenance): ').strip().lower()
            frequency = input('Frequency (daily/weekly/monthly/yearly): ').strip().lower()
            task_name = input('Task name: ').strip()
            area = input('Area/Section: ').strip()
            notes = input('Notes: ').strip()
            add_task(schedule_type, frequency, task_name, area, notes)
            print('Task added.')
        elif choice == '3':
            try:
                task_id = int(input('Task ID: ').strip())
            except ValueError:
                print('Invalid ID.')
                continue
            task_name = input('New task name (leave blank to keep): ').strip() or None
            area = input('New area/section (leave blank to keep): ').strip() or None
            frequency = input('New frequency (leave blank to keep): ').strip().lower() or None
            notes = input('New notes (leave blank to keep): ').strip() or None
            active = input('Active? (yes/no, leave blank to keep): ').strip().lower()
            active_value = None
            if active == 'yes':
                active_value = True
            elif active == 'no':
                active_value = False
            if edit_task(task_id, task_name, area, frequency, notes, active_value):
                print('Task updated.')
            else:
                print('Task not found.')
        elif choice == '4':
            try:
                task_id = int(input('Task ID to remove: ').strip())
            except ValueError:
                print('Invalid ID.')
                continue
            if remove_task(task_id):
                print('Task removed.')
            else:
                print('Task not found.')
        elif choice == '5':
            try:
                task_id = int(input('Task ID to mark done: ').strip())
            except ValueError:
                print('Invalid ID.')
                continue
            note = input('Completion note (optional): ').strip()
            if mark_task_done(task_id, note):
                print('Task marked done.')
            else:
                print('Task not found.')
        elif choice == '6':
            schedule_type = input('Type (cleaning/maintenance): ').strip().lower()
            frequency = input('Frequency (daily/weekly/monthly/yearly or blank for all): ').strip().lower() or None
            due_only = input('Only due items? (yes/no): ').strip().lower() == 'yes'
            filename = f"exports/{schedule_type}_checklist_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            print_checklist(schedule_type, frequency, due_only, filename)
            print(f"Saved checklist to {filename}")
        elif choice == '7':
            due = get_due_tasks()
            if not due:
                print('No cleaning or maintenance tasks are due today.')
            else:
                print('\nTasks due today:')
                for task in due:
                    print(f"{task['schedule_type'].title()} [{task['frequency']}]: {task['task']} (Area: {task['area']}) Due: {task['next_due']}")
        elif choice == '8':
            break
        else:
            print('Invalid choice.')
