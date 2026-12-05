import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

AUTH_COMPLETE = [
    # 1. MANAGED DEVELOPER AUTH & CIAM PLATFORMS
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "WorkOS AuthKit User Management API", "https://workos.com/docs/user-management", "Hosted auth with social login, magic auth, passkeys, and MFA (first 1,000,000 MAU free)", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Clerk User Management & B2B Organizations API", "https://clerk.com/docs/reference/backend-api", "Drop-in sign-in, session JWTs, webhooks, and multi-tenant B2B organizations (free up to 10K MAU / 50K MRU)", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Auth0 (Okta) Management & Authentication API", "https://auth0.com/docs/api", "Enterprise CIAM, 70+ social logins, serverless Actions hooks, and adaptive MFA (free up to 25K MAU)", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Supabase Auth (GoTrue) REST API", "https://supabase.com/docs/guides/auth", "Open-source Postgres-backed auth supporting email, OAuth, magic links, phone OTP & RLS (50K MAU free)", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Firebase Authentication Identity Toolkit REST API", "https://firebase.google.com/docs/reference/rest/auth", "Google-managed user sign-up, OAuth providers, custom claims, and anonymous auth (50K MAU free)", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Kinde Auth, Permissions & Feature Flags API", "https://docs.kinde.com/developer-tools/kinde-api/connect/", "Modern SaaS authentication with built-in RBAC permissions, orgs, and passkeys (10.5K MAU free)", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Stytch B2B & Consumer Passwordless Auth API", "https://stytch.com/docs/api", "API-first email magic links, passkeys, OAuth, fraud/bot protection, and B2B multi-tenancy", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Frontegg B2B SaaS Multi-Tenant Auth API", "https://docs.frontegg.com/reference/getting-started", "Self-serve B2B admin portal, multi-tenant SSO, RBAC, and subscription-gated auth", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "FusionAuth Hybrid & Cloud CIAM REST API", "https://fusionauth.io/docs/apis/", "Single-tenant cloud or self-hosted auth server with OAuth2, OIDC, SAML, MFA, and user migration", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Managed Developer Auth & CIAM Platforms", "Drop-In Auth, Organizations & Social Login", "Amazon Cognito & Microsoft Entra External ID APIs", "https://docs.aws.amazon.com/cognito/latest/developerguide/", "Cloud-native OIDC/OAuth2 user pools, federated identities, and hosted login UIs", "OAuth", "Yes", "Yes", "Global"),

    # 2. OPEN-SOURCE & SELF-HOSTED IDENTITY SERVERS
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Keycloak Open-Source IAM & Admin REST API", "https://www.keycloak.org/docs-api/latest/rest-api/index.html", "Full-featured open-source OIDC, OAuth 2.0, SAML 2.0, native SCIM, LDAP federation & realm management", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Casdoor Open-Source IAM, SSO & AI Agent IdP", "https://casdoor.org/docs/basic/try-with-docker", "Apache-2.0 identity provider supporting OIDC, OAuth 2.0, SAML 2.0, CAS, LDAP, RADIUS, SCIM & passkeys", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "SuperTokens Open-Source Auth & Session API", "https://supertokens.com/docs/", "Self-hostable open-source alternative to Auth0 with automatic JWT rotation, MFA, and multi-tenancy", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Better Auth TypeScript-First Open-Source Auth", "https://www.better-auth.com/docs", "Self-hosted framework-agnostic authentication with 2FA, passkeys, organizations & plugin ecosystem", "No", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Ory Kratos (Identity) & Ory Hydra (OAuth2/OIDC) APIs", "https://www.ory.sh/docs/kratos/reference/api", "Cloud-native headless identity management and OpenID Certified OAuth 2.0 server", "No", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Authentik Open-Source Identity Provider API", "https://docs.goauthentik.io/docs/developer-docs/api/", "Self-hosted SSO, OAuth2/OIDC, SAML, LDAP, forward-auth proxy outposts & user provisioning", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Zitadel Cloud-Native IAM & Audit Trail API", "https://zitadel.com/docs/apis/introduction", "Event-sourced open-source identity infrastructure with OIDC, SAML, passkeys, and B2B orgs", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Logto Open-Source OIDC & Multi-Tenant Auth API", "https://docs.logto.io/api/", "Developer-friendly open-source OIDC identity service with RBAC and prebuilt sign-in flows", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Open-Source & Self-Hosted Identity Servers", "Self-Hosted IAM, OAuth2 & OIDC Providers", "Authelia & Apereo CAS Open-Source SSO Servers", "https://www.authelia.com/integration/openid-connect/introduction/", "Lightweight reverse-proxy 2FA/OIDC portal (Authelia) and academic/enterprise CAS SSO server", "No", "Yes", "Yes", "Global"),

    # 3. ENTERPRISE SSO, DIRECTORY SYNC & FEDERATION
    ("Authentication & Authorization", "Enterprise SSO, Directory Sync & Federation", "SAML 2.0, OIDC & SCIM Provisioning", "WorkOS Enterprise SSO & SCIM Directory Sync API", "https://workos.com/docs/reference", "Single unified API for SAML/OIDC enterprise SSO, SCIM user provisioning, and self-serve Admin Portal", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Enterprise SSO, Directory Sync & Federation", "SAML 2.0, OIDC & SCIM Provisioning", "Okta Workforce Identity & SCIM Provisioning API", "https://developer.okta.com/docs/reference/", "Enterprise SAML/OIDC app federation, lifecycle management, and SCIM 2.0 directory sync", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Enterprise SSO, Directory Sync & Federation", "SAML 2.0, OIDC & SCIM Provisioning", "Google Cloud Identity Free SAML/OIDC IdP API", "https://cloud.google.com/identity/docs/apis", "Free SAML 2.0 & OIDC workforce identity provider and directory API for up to 50 users", "OAuth", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Enterprise SSO, Directory Sync & Federation", "SAML 2.0, OIDC & SCIM Provisioning", "JumpCloud & OneLogin Cloud Directory APIs", "https://docs.jumpcloud.com/api/", "Cloud LDAP, RADIUS, SAML SSO, and device-bound identity management", "apiKey", "Yes", "Yes", "Global"),

    # 4. PASSWORDLESS, PASSKEYS (FIDO2/WEBAUTHN) & MFA
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Biometric Passkeys (FIDO2 / WebAuthn)", "Descope Passwordless & Passkey Workflow API", "https://docs.descope.com/api", "No-code/API-driven FIDO2 passkeys, biometrics, magic links, and adaptive MFA risk checks", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Biometric Passkeys (FIDO2 / WebAuthn)", "Corbado Passkeys-First WebAuthn REST API", "https://docs.corbado.com/", "Add Apple/Google/Windows FIDO2 biometric passkeys with cross-device fallback via REST", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Multi-Factor Verification (OTP, Push & TOTP)", "Twilio Verify (SMS, WhatsApp, Voice & TOTP) API", "https://www.twilio.com/docs/verify/api", "Turnkey multi-channel 2FA/OTP verification across SMS, WhatsApp, email, and authenticator apps", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Multi-Factor Verification (OTP, Push & TOTP)", "Cisco Duo Security MFA & Push Auth API", "https://duo.com/docs/authapi", "Out-of-band mobile push 2FA, hardware tokens, and device trust verification", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Global KYC & Biometric Liveness Verification", "Didit Free-Tier Identity Verification & Sanctions API", "https://docs.didit.me/", "Developer-first ID document, selfie liveness, and 1,300+ sanctions list checks with free sandbox", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Passwordless, Passkeys & MFA", "Global KYC & Biometric Liveness Verification", "Stripe Identity & Persona Document Verification APIs", "https://docs.stripe.com/identity", "Global government ID capture, biometric selfie matching, and automated KYC verification flows", "apiKey", "Yes", "Yes", "Global"),

    # 5. MACHINE-TO-MACHINE (M2M), API KEYS & ZERO-TRUST AUTH
    ("Authentication & Authorization", "Machine-to-Machine (M2M) & API Key Auth", "API Key Management & Zero-Trust Gateways", "Unkey Open-Source API Key Management & Rate-Limit API", "https://www.unkey.com/docs/api-reference/overview", "Issue, verify, rotate, revoke, and rate-limit developer API keys at the edge in milliseconds", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Machine-to-Machine (M2M) & API Key Auth", "API Key Management & Zero-Trust Gateways", "Cloudflare Access & Zero Trust Identity API", "https://developers.cloudflare.com/api/resources/zero_trust/", "Identity-aware proxy policies, M2M service tokens, and device posture authentication", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Machine-to-Machine (M2M) & API Key Auth", "API Key Management & Zero-Trust Gateways", "HashiCorp Vault Identity & Dynamic Secrets Auth API", "https://developer.hashicorp.com/vault/api-docs/auth", "AppRole, OIDC, Kubernetes, and short-lived dynamic token authentication for backend workloads", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Machine-to-Machine (M2M) & API Key Auth", "API Key Management & Zero-Trust Gateways", "SPIFFE / SPIRE Cloud-Native Workload Identity API", "https://spiffe.io/docs/latest/spiffe-about/overview/", "CNCF cryptographic X.509 and JWT workload identity framework eliminating static API secrets", "No", "Yes", "Yes", "Global"),

    # 6. FINE-GRAINED AUTHORIZATION, RBAC & POLICY ENGINES
    ("Authentication & Authorization", "Fine-Grained Authorization & Policy Engines", "ReBAC, ABAC & Policy-as-Code", "OpenFGA (CNCF Zanzibar Authorization) API", "https://openfga.dev/api/service", "Open-source Google Zanzibar-inspired Relationship-Based Access Control (ReBAC) engine", "No", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Fine-Grained Authorization & Policy Engines", "ReBAC, ABAC & Policy-as-Code", "Cerbos & Permit.io Policy-as-Code Authorization APIs", "https://docs.cerbos.dev/cerbos/latest/api/", "Decoupled RBAC/ABAC/ReBAC permission checks and audit logs for microservices", "apiKey", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Fine-Grained Authorization & Policy Engines", "ReBAC, ABAC & Policy-as-Code", "Casbin Open-Source ACL, RBAC & ABAC Engine", "https://casbin.org/docs/overview", "Multi-language authorization library and server supporting ACL, RBAC, ABAC, and RESTful models", "No", "Yes", "Yes", "Global"),
    ("Authentication & Authorization", "Fine-Grained Authorization & Policy Engines", "Token Validation & OAuth Utilities", "OAuth 2.0 / OIDC Discovery & JWKS Endpoint Standards", "https://openid.net/specs/openid-connect-discovery-1_0.html", "Standardized `.well-known/openid-configuration` and JSON Web Key Set (JWKS) token verification", "No", "Yes", "Yes", "Global"),

    # 7. INDIAN SOVEREIGN IDENTITY, SSO & KYC AUTHENTICATION (INDIA)
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "MeriPehchaan (National Single Sign-On) API v2.4", "https://dlpartners.meripehchaan.gov.in/", "MeitY OAuth 2.0 national SSO authenticating 70+ crore citizens with consented DigiLocker profile & documents", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "API Setu DigiLocker Requester OAuth & Consent API", "https://apisetu.gov.in/digilocker", "Official OAuth 2.0 credential exchange to fetch verified PDF/XML citizen documents from DigiLocker", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "EntityLocker (MeitY Business & MSME Digital Wallet API)", "https://entity.digilocker.gov.in/", "Official business counterpart to DigiLocker for consented MCA, GST, Udyam, FSSAI & MSME verification", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "JanParichay Govt Employee & Department SSO Gateway", "https://janparichay.meripehchaan.gov.in/", "NIC unified single sign-on and MFA gateway for Indian central & state government portals", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "UIDAI Aadhaar Authentication, OTP & Offline e-KYC", "https://uidai.gov.in/", "Biometric, demographic, OTP authentication and digitally signed Paperless Offline e-KYC XML standards", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Government of India SSO & Digital Wallets", "CCA Aadhaar eSign & DSC Authentication Framework", "https://cca.gov.in/", "IT Act compliant citizen authentication and legally binding digital signature verification in India", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Regulated BFSI CKYC, PAN, KRA & Voter ID Verification", "CERSAI CKYC (Central KYC Records Registry) API", "https://www.ckycindia.in/", "14-digit CKYC number search and regulated inter-usable KYC record download for Indian BFSI", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Regulated BFSI CKYC, PAN, KRA & Voter ID Verification", "SEBI KRA (CVL, NDML, Karvy, DotEx) Investor KYC API", "https://www.cvlkra.com/", "Verify Indian securities market investor KYC registration, Aadhaar seeding, and compliance status", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Regulated BFSI CKYC, PAN, KRA & Voter ID Verification", "NSDL / Protean & UTIITSL PAN Authentication API", "https://www.proteantech.in/", "Official TIN-NSDL PAN status, name/DOB demographic match, and Aadhaar-PAN link verification", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Regulated BFSI CKYC, PAN, KRA & Voter ID Verification", "ECI EPIC Voter ID Verification API (API Setu)", "https://apisetu.gov.in/", "Verify Indian Elector Photo Identity Card (EPIC) number, name, and assembly constituency details", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "miniOrange India CIAM, Workforce IAM & Adaptive MFA", "https://www.miniorange.com/", "Indian enterprise IAM platform with 5,000+ integrations, SAML, OIDC, passkeys, and 15+ MFA methods", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "Sandbox.co.in Unified Indian KYC & KYB REST API", "https://sandbox.co.in/kyc", "Developer-first REST APIs for Aadhaar DigiLocker, PAN, GSTIN, MCA CIN/DIN & Penny-Drop verification", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "Setu (Pine Labs) DigiLocker, PAN & Bank Auth API", "https://docs.setu.co/", "Indian identity verification APIs for DigiLocker OAuth, PAN, GSTIN, and instant Penny Drop", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "Karza (Perfios) Total KYC & Entity Due Diligence API", "https://karza.in/", "700+ Indian government & regulatory identity, employment, GST, and corporate authentication endpoints", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "IDfy & Digio Indian Video KYC (V-CIP) & eSign APIs", "https://www.idfy.com/", "RBI-compliant Video KYC (V-CIP), CKYC, DigiLocker, and Aadhaar eSign onboarding APIs", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "AuthBridge & Signzy Regulated Indian Identity Auth", "https://authbridge.com/", "Automated Indian identity, employment, criminal record, and CKYC authentication APIs", "apiKey", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "Sahamati Account Aggregator (AA) Consent & Financial Auth", "https://sahamati.org.in/", "RBI-regulated digital consent token framework for authenticating access to Indian bank & tax records", "OAuth", "Yes", "Yes", "India"),
    ("Authentication & Authorization", "Indian Sovereign Identity, SSO & KYC Auth", "Indian Enterprise IAM, Video KYC & Consent Gateways", "Truecaller 1-Tap Indian Mobile Number Verification API", "https://docs.truecaller.com/", "Instant OTP-less mobile number authentication and verified user profile handshake for Indian apps", "apiKey", "Yes", "Yes", "India"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis WHERE category != 'Authentication & Authorization'").fetchall()]

for item in AUTH_COMPLETE:
    rows.append({
        "category": item[0],
        "sub_category": item[1],
        "sub_sub_category": item[2],
        "name": item[3],
        "url": item[4],
        "description": item[5],
        "auth": item[6],
        "https": item[7],
        "cors": item[8],
        "region": item[9],
    })

conn.execute("DELETE FROM apis;")
conn.executemany(
    """INSERT INTO apis
       (category, sub_category, sub_sub_category, name, url, description, auth, https, cors, region)
       VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors, :region)""",
    rows,
)
conn.commit()

au_total = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Authentication & Authorization'").fetchone()[0]
au_india = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Authentication & Authorization' AND region='India'").fetchone()[0]
au_global = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Authentication & Authorization' AND region='Global'").fetchone()[0]
subs = conn.execute("SELECT sub_category, COUNT(*) FROM apis WHERE category='Authentication & Authorization' GROUP BY sub_category ORDER BY sub_category").fetchall()
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Category #6 (Authentication & Authorization) Exhaustive Upgrade Verified:")
print(f"  - Total APIs: {au_total} ({au_global} Global + {au_india} India)")
for s, cnt in subs:
    print(f"    * {s}: {cnt} APIs")
