from models import Level, Role, Style

ROLES = [role.value for role in Role]
LEVELS = [level.value for level in Level]
LEVEL_VALS = {LEVELS[i]: i for i in range(len(LEVELS))}
MAX_LEVEL_DIFF = 1
STYLES = [style.value for style in Style]
