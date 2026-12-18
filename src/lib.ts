export const base = import.meta.env.BASE_URL.replace(/\/?$/, '/');

/** Turn "/images/x.jpg" or "images/x.jpg" into a path that works with the site's base. */
export function asset(path: string) {
  if (!path) return '';
  if (/^https?:\/\//.test(path)) return path;
  return base + path.replace(/^\//, '');
}

/** Pull the 11-character YouTube id out of any YouTube link (or accept a bare id). */
export function ytId(input: string) {
  const s = (input || '').trim();
  if (/^[\w-]{11}$/.test(s)) return s;
  const m = s.match(/(?:youtu\.be\/|v=|embed\/|shorts\/|live\/)([\w-]{11})/);
  return m ? m[1] : '';
}

export type Show = { date: string; time?: string; venue: string; city?: string; link?: string; note?: string };
export type Video = { url: string; title?: string; place?: string; when?: string; featured?: boolean };

/** Parse "2027-01-15" as a local date (no timezone shift). */
export function parseDay(d: string) {
  const [y, m, day] = (d || '').slice(0, 10).split('-').map(Number);
  return new Date(y, (m || 1) - 1, day || 1);
}

const DAYS = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'];
const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];

export function dayLabel(d: string) { return DAYS[parseDay(d).getDay()]; }
export function dateLabel(d: string) { const x = parseDay(d); return `${MONTHS[x.getMonth()]} ${x.getDate()}`; }
export function yearOf(d: string) { return parseDay(d).getFullYear(); }

export function splitShows(shows: Show[], today = new Date()) {
  const t = new Date(today.getFullYear(), today.getMonth(), today.getDate()).getTime();
  const valid = shows.filter((s) => s && s.date && s.venue);
  const upcoming = valid.filter((s) => parseDay(s.date).getTime() >= t).sort((a, b) => a.date.localeCompare(b.date));
  const past = valid.filter((s) => parseDay(s.date).getTime() < t).sort((a, b) => b.date.localeCompare(a.date));
  return { upcoming, past };
}
