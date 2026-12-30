export interface CveItem {
  id: string;
  name: string;
  product: string;
  dateAdded: string;
  ransomware: boolean;
}

const KEV_URL =
  'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json';

/**
 * Latest entries from CISA's Known Exploited Vulnerabilities (KEV) catalog.
 * Fetched at build time. Returns an empty list if the feed is not reachable.
 */
export async function getLatestCves(limit = 5): Promise<CveItem[]> {
  try {
    const res = await fetch(KEV_URL, { signal: AbortSignal.timeout(8000) });
    if (!res.ok) return [];
    const data = (await res.json()) as {
      vulnerabilities?: Array<{
        cveID: string;
        vendorProject: string;
        product: string;
        vulnerabilityName: string;
        dateAdded: string;
        knownRansomwareCampaignUse: string;
      }>;
    };
    const list = data.vulnerabilities ?? [];
    return [...list]
      .sort((a, b) => (a.dateAdded < b.dateAdded ? 1 : -1))
      .slice(0, limit)
      .map((v) => ({
        id: v.cveID,
        name: v.vulnerabilityName,
        product: `${v.vendorProject} ${v.product}`.trim(),
        dateAdded: v.dateAdded,
        ransomware: (v.knownRansomwareCampaignUse || '').toLowerCase() === 'known',
      }));
  } catch {
    return [];
  }
}
