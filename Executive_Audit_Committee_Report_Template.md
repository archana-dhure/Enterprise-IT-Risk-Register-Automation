# Executive Audit & Risk Committee Summary Report (Template)

### 1. Engagement Overview & Assurance Rating
- **Audit Scope:** IT General Controls (ITGC), Cyber Resilience (CSCRF), and Third-Party Outsourcing Governance
- **Overall Control Environment Rating:** `Satisfactory with Improvements Needed`
- **Total Controls Tested:** 42 | **Effective:** 34 | **Exceptions Noted:** 8 (1 Critical, 3 High, 4 Medium)

---

### 2. Summary of Key Observations & Management Action Plans (MAP)

| Obs ID | Control Area | Risk Rating | Root Cause Summary | Agreed Management Action | Target Date | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AUD-01** | Privileged Access (PAM) | **Critical** | 4 database admin IDs bypassed PAM vault session logging | Onboard all DB admin accounts into PAM with mandatory MFA & session recording | 30 Days | In Progress |
| **AUD-02** | Third-Party Risk (TPRM) | **High** | Critical API vendor lacked current SOC 2 Type II report & Right-to-Audit addendum | Execute contract addendum and complete onsite security assessment | 45 Days | Open |
| **AUD-03** | Change Management | **High** | 2 emergency production patches lacked post-facto CAB ratification within 48h | Configure automated ITSM workflow escalation for unratified emergency tickets | 15 Days | Closed |
| **AUD-04** | User Access Review | **Medium** | Quarterly UAR sign-off delayed by 18 days for 1 business unit | Enforce automated access suspension for uncertified accounts past SLA | 30 Days | Open |

---

### 3. Systemic Governance Recommendations
1. **Continuous Control Monitoring (CCM):** Automate daily reconciliation between HR exit feeds and Active Directory de-provisioning logs.
2. **Vendor Tiering Refresh:** Re-classify all API-connected fintech partners under Tier-1 Critical Outsourcing norms prior to annual contract renewal.
