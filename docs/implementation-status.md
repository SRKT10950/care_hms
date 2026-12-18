# HMS development foundation

Target stack: Django REST Framework, PostgreSQL, Channels/Daphne, Redis, LWC OSS/LWR.

Public appointment booking without login; staff authentication and role-scoped access for ADMIN, DOCTOR, NURSE, RECEPTIONIST, PHARMACIST, LAB_TECH.

Requirements: environment-only secrets, secure bootstrap administrator, UUID records, atomic clinical and billing operations, immutable audit records, post-commit realtime notifications, no demo data.

This branch is incomplete. Initial migrations, REST endpoints, frontend, deployment and tests are not yet verified. Do not deploy for patient care.
