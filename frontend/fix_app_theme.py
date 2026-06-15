from pathlib import Path
path = Path('lib/app_theme.dart')
text = path.read_text(encoding='utf-8')
replacements = {
    'static const Color background = ListlyColors.backgroundLight;': 'static Color get background => AppColors.background;',
    'static const Color primary = ListlyColors.primary;': 'static Color get primary => AppColors.primary;',
    'static const Color primaryLight = ListlyColors.primaryLight;': 'static Color get primaryLight => AppColors.primaryLight;',
    'backgroundColor: ListlyColors.primary,': 'backgroundColor: AppColors.primary,',
    'disabledBackgroundColor: ListlyColors.primary.withOpacity(0.4),': 'disabledBackgroundColor: AppColors.primary.withOpacity(0.4),',
    'foregroundColor: ListlyColors.primary,': 'foregroundColor: AppColors.primary,',
    'side: const BorderSide(color: ListlyColors.primary, width: 1.5),': 'side: BorderSide(color: AppColors.primary, width: 1.5),',
    'floatingLabelStyle: const TextStyle(\n          color: ListlyColors.primary,': 'floatingLabelStyle: TextStyle(\n          color: AppColors.primary,',
    'selectedItemColor: ListlyColors.primary,': 'selectedItemColor: AppColors.primary,',
    'selectedColor: ListlyColors.primaryLight,': 'selectedColor: AppColors.primaryLight,',
    'primary: ListlyColors.primary,': 'primary: AppColors.primary,',
    'primary: ListlyColors.primary,\n    onPrimary: Colors.white,': 'primary: AppColors.primary,\n    onPrimary: Colors.white,',
}
for old, new in replacements.items():
    if old not in text:
        print(f'WARNING: did not find exact text: {old}')
    text = text.replace(old, new)
path.write_text(text, encoding='utf-8')
print('patched app_theme replacements')
