"""Small inline SVG icons shared by the Proteus website templates."""

from html import escape


PATHS = {
    'arrow-up-right': '<path d="M5 19 19 5M5 5h14v14"/>',
    'arrow-right': '<path d="M4 12h16m-6-6 6 6-6 6"/>',
    'arrow-left': '<path d="M20 12H4m6-6-6 6 6 6"/>',
    'arrow-down': '<path d="M12 4v16m-6-6 6 6 6-6"/>',
    'play': '<path d="m7 4 14 8-14 8Z" fill="currentColor" stroke="none"/>',
    'pause': '<path d="M7 5h3v14H7Zm7 0h3v14h-3Z" fill="currentColor" stroke="none"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'close': '<path d="m6 6 12 12M6 18 18 6"/>',
    'asterisk': '<path d="M12 2v20M2 12h20M5 5l14 14M5 19 19 5"/>',
    'check': '<path d="m4 12.5 5 5L20 6.5"/>',
    'award': '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.5-1.5 8 5-3 5 3-1.5-8"/>',
    'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.4c2.1.7 3.5 2.8 3.5 5.6"/>',
    'pitch': '<rect x="2.5" y="5" width="19" height="14" rx="1"/><path d="M12 5v14M2.5 9.5h3v5h-3M21.5 9.5h-3v5h3"/><circle cx="12" cy="12" r="2.6"/>',
    'shirt': '<path d="M8 3 3 6l2 4 2.5-1v12h9V9l2.5 1 2-4-5-3c-.5 1.7-2.1 3-4 3S8.5 4.7 8 3Z"/>',
    'video': '<rect x="2.5" y="5" width="15" height="14" rx="2"/><path d="m17.5 10 4-2.5v9l-4-2.5"/>',
    'clipboard': '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.5h6V4M8.5 10h7M8.5 14h7M8.5 18h4"/>',
    'pulse': '<path d="M2.5 12h4l2.5-6 4 12 2.5-6h6"/>',
    'phone': '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
}


def icon(name, *, data_icon=None, hidden=False):
    """Render decorative vector artwork without relying on platform glyphs."""
    artwork = PATHS[name]
    data = f' data-icon="{escape(data_icon, quote=True)}"' if data_icon else ''
    visibility = ' hidden' if hidden else ''
    return (
        f'<svg class="icon icon-{name}" viewBox="0 0 24 24" '
        f'aria-hidden="true" focusable="false" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"{data}{visibility}>'
        f'{artwork}</svg>'
    )
