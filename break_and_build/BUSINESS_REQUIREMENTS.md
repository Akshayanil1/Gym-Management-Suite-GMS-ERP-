# Break & Build Gym Management System

## Business Requirement Document (BRD)

**Document Version:** 1.0  
**Date:** March 28, 2026  
**Author:** Kilo AI Assistant  
**Project:** Unified Gym Management Tool (UGMT)  
**Framework:** Frappe ERPNext v16  
**Platform:** Web / Mobile Web

---

## 1. Executive Summary

### 1.1 Purpose

This Business Requirement Document (BRD) outlines the comprehensive requirements for a modern, premium gym management system designed to streamline operations for gym staff, reduce learning curve, and provide maximum flexibility through customization options. The system shall support all existing features while incorporating additional capabilities that may be required for seamless gym operations.

### 1.2 Scope

The Break & Build Gym Management System is a full-featured ERPNext application that encompasses:

- **Member Management**: Complete member lifecycle from onboarding to renewal
- **Check-in Operations**: Multi-method check-in (Manual, Biometric, RFID, QR Code)
- **Class Management**: Scheduling, booking, and dynamic pricing
- **Billing & Payments**: UPI, invoicing, payment tracking
- **Communications**: WhatsApp integration for notifications
- **Intelligence**: ML-powered churn prediction (Enterprise tier)
- **Public Website**: Responsive member-facing portal
- **Member Portal**: Self-service dashboard for members

### 1.3 Target Users

| User Role | Description |
|----------|------------|
| **Front Desk Staff** | Day-to-day member check-in, new member registration, payments |
| **Trainers** | Class delivery, member assistance |
| **Managers** | Reports, member management, billing oversight |
| **Administrators** | System configuration, integrations, staff management |
| **Members** | Self-service portal, class booking, profile management |

---

## 2. Current System Overview (As-Is)

### 2.1 Technology Stack

| Component | Technology |
|-----------|------------|
| **Framework** | Frappe ERPNext v16 |
| **Frontend** | HTML/Jinja2, Vanilla JavaScript |
| **Styling** | Custom CSS (Dark Premium Theme) |
| **Database** | MariaDB |
| **Python** | >=3.14 |
| **Tier System** | Basic / Pro / Enterprise |

### 2.2 Existing Modules

#### Module 1: Gym Core (Central Configuration)

| DocType | Purpose |
|--------|---------|
| **Gym Member** | Primary member record with bio, contact, membership details, measurements |
| **Gym Settings** | Global configuration with tier-based feature gating |
| **Membership Plan** | Plan definitions with pricing, duration, features |
| **Member Measurement** | Body measurement tracking child table |
| **Plan Feature** | Plan feature checklist child table |

**Key Features:**
- Auto-creation of ERPNext Customer on member save
- Auto-calculation of BMI from measurements
- Auto-expiry of membership based on plan duration
- Tier-based feature gating (Basic/Pro/Enterprise)

#### Module 2: Gym Operations (Check-in & Access)

| DocType | Purpose |
|--------|---------|
| **Member Checkin** | Check-in/check-out tracking with duration calculation |
| **Access Device** | IoT access device registry |

**Check-in Methods:** Manual | Biometric | RFID | QR Code

**Key Features:**
- Auto-increment of member check-in count
- Duration auto-calculation on checkout
- Warning on inactive member check-in (non-blocking)
- Auto-checkout after 4 hours of inactivity

#### Module 3: Gym Classes (Scheduling & Booking)

| DocType | Purpose |
|--------|---------|
| **Class Type** | Class category definitions |
| **Class Schedule** | Individual class instances with bookings |
| **Gym Trainer** | Trainer profiles |
| **Class Booking** | Booking records child table |

**Key Features:**
- Dynamic pricing: +35% surge when >80% booked AND within 48h of start
- Capacity management with available slots calculation
- Member booking validation (active membership required)
- Duplicate booking prevention

#### Module 4: Gym Billing (Payments)

| DocType | Purpose |
|--------|---------|
| **Payment Link Log** | UPI payment link tracking |
| **WhatsApp Log** | WhatsApp API communication audit |

**Key Features:**
- UPI deep-link generation for payments
- WhatsApp template messaging via Meta Cloud API
- Payment status tracking (Generated/Sent/Paid/Expired)

#### Module 5: Gym Intelligence (Analytics)

| DocType | Purpose |
|--------|---------|
| **Churn Prediction Log** | ML model predictions and actions |

**ML Features (Enterprise Tier):**
- RandomForest Classifier (100 trees, max_depth=5)
- Features: days_since_last_checkin, avg_weekly_attendance, contract_days_remaining, total_spend, months_as_member
- Automatic CRM task creation for high-risk members

#### Module 6: Gym Website (Public Pages)

| Route | Page |
|-------|------|
| `/` | Home |
| `/plans` | Membership Plans |
| `/classes` | Class Schedule |
| `/trainers` | Trainers |
| `/about` | About Us |
| `/contact` | Contact Us |
| `/member` | Member Portal |

**Design System:** Dark premium theme with orange (#FF6B2C) primary, purple (#7C3AED) secondary, green (#06D6A0) accent

### 2.3 API Endpoints

| Endpoint | Module | Auth | Description |
|----------|--------|------|-------------|
| `get_active_plans` | website | Public | Get membership plans |
| `get_trainers` | website | Public | Get trainers |
| `get_gym_info` | website | Public | Get gym info |
| `submit_contact` | website | Public | Submit contact form |
| `get_public_classes` | classes | Public | Get class schedule |
| `search_member` | members | Auth | Search members |
| `get_member_dashboard` | members | Auth | Get member dashboard |
| `manual_checkin` | checkin | Auth | Quick check-in |
| `manual_checkout` | checkin | Auth | Quick check-out |
| `biometric_checkin` | checkin | Auth | Process biometric |
| `book_class` | classes | Auth | Book class |
| `generate_upi_link` | billing | Auth | UPI payment link |

### 2.4 Scheduled Tasks

| Frequency | Task | Description |
|----------|------|-------------|
| Daily | `send_renewal_reminders` | WhatsApp renewal reminders |
| Daily | `expire_memberships` | Auto-expire memberships |
| Daily | `run_churn_prediction` | ML churn prediction (Enterprise) |
| Hourly | `auto_checkout_members` | Auto-checkout after 4 hours |

### 2.5 Existing Integrations

| Integration | Tier | Description |
|------------|------|-------------|
| **WhatsApp Cloud API** | Pro+ | Template messaging |
| **UPI Payments** | Pro+ | Deep-link generation |
| **MQTT/IoT** | Enterprise | Biometric access control |
| **MiroFish** | Enterprise | Swarm intelligence (client only) |
| **OpenViking** | Enterprise | Context DB (client only) |

### 2.6 ERPNext Integration Points

| Integration | Purpose |
|------------|---------|
| Customer | Auto-created for members |
| Item | Auto-created for plans and class types |
| Sales Invoice | Membership billing |
| Lead | Website contact submissions |
| Task | Retention tasks from churn prediction |
| Employee | Trainer linking |
| Branch | Multi-branch support |

---

## 3. Gap Analysis

### 3.1 Identified Gaps

| Gap | Priority | Module | Description |
|-----|----------|-------|-------------|
| **No custom reports** | High | All | Missing analytical reports |
| **No inventory/merchandise** | Medium | Billing | No product sales tracking |
| **No personal training** | Medium | Classes | No 1-on-1 session management |
| **No diet/nutrition** | Low | Intelligence | No nutrition planning |
| **No equipment management** | Low | Operations | No equipment tracking |
| **No staff scheduling** | Medium | Operations | No employee scheduling |
| **No workout plans** | Medium | Intelligence | No workout builder |
| **No referrals tracked** | Medium | Core | Referral program incomplete |
| **No attendance/payroll** | Low | Billing | No staff payroll |
| **No QR class check-in** | Low | Classes | QR for class attendance |
| **No mobile app** | Low | Website | No native mobile app |
| **No push notifications** | Medium | Communications | No push notifications |
| **No gamification** | Low | Intelligence | No loyalty points |
| **No email notifications** | Medium | Communications | Only WhatsApp |
| **No offline mode** | Low | Operations | No offline capability |

### 3.2 Member Portal Gaps

| Gap | Description |
|-----|-------------|
| `/member/checkins` | Referenced but not implemented |
| `/member/payments` | Referenced but not implemented |
| Class booking UI | Missing from portal |
| Profile editing | No self-service profile update |

---

## 4. Functional Requirements

### 4.1 Member Management (REQ-MEM-001)

#### 4.1.1 Member Registration

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-MEM-001 | Quick new member registration form (5 fields max) | High | Functional |
| REQ-MEM-002 | Bulk member import via CSV | Medium | Functional |
| REQ-MEM-003 | Quick member search (name, phone, email, biometric ID) | High | Functional |
| REQ-MEM-004 | Duplicate member detection | High | Functional |
| REQ-MEM-005 | Walk-in registration with instant membership | High | Functional |

#### 4.1.2 Member Profile

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-MEM-006 | Complete profile with photo, contact, emergency info | High | Functional |
| REQ-MEM-007 | Medical conditions and allergies tracking | High | Functional |
| REQ-MEM-008 | Document storage (ID proof, medical reports) | Medium | Functional |
| REQ-MEM-009 | Activity timeline view | Medium | Functional |
| REQ-MEM-010 | Member notes (internal staff notes) | Medium | Functional |

#### 4.1.3 Membership Lifecycle

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-MEM-011 | Membership status: Active/Expired/Frozen/Cancelled/Pending | High | Functional |
| REQ-MEM-012 | Plan change (upgrade/downgrade) with pro-rated billing | High | Functional |
| REQ-MEM-013 | Membership freeze (extend validity) | High | Functional |
| REQ-MEM-014 | Auto-renewal reminders (7, 3, 1 days) | High | Functional |
| REQ-MEM-015 | Membership transfer to another member | Low | Functional |
| REQ-MEM-016 | Multi-plan membership (gym + classes) | Medium | Functional |

#### 4.1.4 Referrals

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-MEM-017 | Referral code generation per member | Medium | Functional |
| REQ-MEM-018 | Referral tracking and rewards | Medium | Functional |
| REQ-MEM-019 | Referral analytics | Low | Functional |

### 4.2 Check-in Operations (REQ-CHK-001)

#### 4.2.1 Check-in Methods

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CHK-001 | Manual check-in via desk search | High | Functional |
| REQ-CHK-002 | Biometric (fingerprint) check-in | High | Functional |
| REQ-CHK-003 | RFID card/tag check-in | High | Functional |
| REQ-CHK-004 | QR code check-in (phone display) | Medium | Functional |
| REQ-CHK-005 | QR code class attendance | Medium | Functional |

#### 4.2.2 Check-in Features

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CHK-006 | Instant check-in with name display | High | Functional |
| REQ-CHK-007 | Warning for inactive/frozen members | High | Functional |
| REQ-CHK-008 | Auto-checkout after configurable hours | High | Functional |
| REQ-CHK-009 | Guest/visitor check-in tracking | Medium | Functional |
| REQ-CHK-010 | Multi-branch check-in | Medium | Functional |

#### 4.2.3 Access Control (Enterprise)

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CHK-011 | MQTT integration for door access | High | Functional |
| REQ-CHK-012 | Real-time access logging | High | Functional |
| REQ-CHK-013 | Access device management | High | Functional |
| REQ-CHK-014 | Schedule-based access hours | Medium | Functional |

### 4.3 Class Management (REQ-CLS-001)

#### 4.3.1 Class Scheduling

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CLS-001 | Create recurring class schedules | High | Functional |
| REQ-CLS-002 | Bulk schedule import | Medium | Functional |
| REQ-CLS-003 | Class waitlist when full | Medium | Functional |
| REQ-CLS-004 | Class cancellation with auto-notification | High | Functional |
| REQ-CLS-005 | Class rescheduling | Medium | Functional |

#### 4.3.2 Class Booking

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CLS-006 | Member class booking via portal | High | Functional |
| REQ-CLS-007 | Staff-assisted booking | High | Functional |
| REQ-CLS-008 | Class credit deduction | High | Functional |
| REQ-CLS-009 | Drop-in class payment | High | Functional |
| REQ-CLS-010 | Booking cancellation (2-hour window) | Medium | Functional |
| REQ-CLS-011 | Booking reminder notifications | Medium | Functional |

#### 4.3.3 Dynamic Pricing

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CLS-012 | Surge pricing (current: +35% at 80% + 48h) | High | Functional |
| REQ-CLS-013 | Configurable surge thresholds | Medium | Functional |
| REQ-CLS-014 | Early-bird discount pricing | Low | Functional |
| REQ-CLS-015 | Multi-class package discounts | Low | Functional |

#### 4.3.4 Personal Training

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CLS-016 | 1-on-1 session scheduling | Medium | Functional |
| REQ-CLS-017 | PT package sales | Medium | Functional |
| REQ-CLS-018 | PT session attendance tracking | Medium | Functional |
| REQ-CLS-019 | Trainer availability management | Medium | Functional |

### 4.4 Billing & Payments (REQ-BIL-001)

#### 4.4.1 Invoicing

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-BIL-001 | Auto-invoice on membership purchase | High | Functional |
| REQ-BIL-002 | Manual invoice creation | High | Functional |
| REQ-BIL-003 | Invoice customization | Medium | Functional |
| REQ-BIL-004 | Partial payment tracking | Medium | Functional |
| REQ-BIL-005 | Refund processing | Medium | Functional |

#### 4.4.2 Payment Methods

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-BIL-006 | UPI deep-link generation | High | Functional |
| REQ-BIL-007 | WhatsApp payment link delivery | High | Functional |
| REQ-BIL-008 | Cash payment recording | High | Functional |
| REQ-BIL-009 | Card payment recording | High | Functional |
| REQ-BIL-010 | Bank transfer recording | Medium | Functional |
| REQ-BIL-011 | Payment reconciliation | Medium | Functional |

#### 4.4.3 Payment Tracking

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-BIL-012 | Payment status tracking | High | Functional |
| REQ-BIL-013 | Payment link aging (expiration) | High | Functional |
| REQ-BIL-014 | Overdue payment alerts | Medium | Functional |
| REQ-BIL-015 | Payment history per member | High | Functional |

#### 4.4.4 Merchandise (Future)

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-BIL-016 | Product catalog | Low | Functional |
| REQ-BIL-017 | POS sales | Low | Functional |
| REQ-BIL-018 | Inventory tracking | Low | Functional |

### 4.5 Communications (REQ-COM-001)

#### 4.5.1 WhatsApp Integration

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-COM-001 | Renewal reminder (Pro+) | High | Functional |
| REQ-COM-002 | Payment link delivery (Pro+) | High | Functional |
| REQ-COM-003 | Custom template messaging | Medium | Functional |
| REQ-COM-004 | Bulk messaging | Medium | Functional |
| REQ-COM-005 | Message delivery tracking | High | Functional |

#### 4.5.2 Email (Future)

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-COM-006 | Email notifications | Medium | Functional |
| REQ-COM-007 | Email template customization | Medium | Functional |
| REQ-COM-008 | Bulk email campaigns | Low | Functional |

#### 4.5.3 SMS

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-COM-009 | SMS notifications | Low | Functional |
| REQ-COM-010 | SMS gateway integration | Low | Functional |

### 4.6 Reports & Analytics (REQ-RPT-001)

#### 4.6.1 Operational Reports

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-RPT-001 | Daily check-in report | High | Functional |
| REQ-RPT-002 | Membership status report | High | Functional |
| REQ-RPT-003 | Revenue report | High | Functional |
| REQ-RPT-004 | Class attendance report | High | Functional |
| REQ-RPT-005 | Trainer performance report | Medium | Functional |
| REQ-RPT-006 | Capacity utilization report | Medium | Functional |

#### 4.6.2 Analytics Dashboard

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-RPT-007 | Real-time dashboard | High | Functional |
| REQ-RPT-008 | Member trends | Medium | Functional |
| REQ-RPT-009 | Revenue trends | Medium | Functional |
| REQ-RPT-010 | Retention metrics | Medium | Functional |

### 4.7 Intelligence (REQ-INT-001)

#### 4.7.1 Churn Prediction (Enterprise)

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-INT-001 | ML churn prediction | High | Functional |
| REQ-INT-002 | Configurable threshold | High | Functional |
| REQ-INT-003 | Auto task creation | High | Functional |
| REQ-INT-004 | Prediction history | Medium | Functional |

#### 4.7.2 Business Intelligence

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-INT-005 | Member lifetime value | Medium | Functional |
| REQ-INT-006 | Best performing plans | Medium | Functional |
| REQ-INT-007 | Peak hours analysis | Medium | Functional |
| REQ-INT-008 | Trainer productivity metrics | Low | Functional |

### 4.8 Member Portal (REQ-POR-001)

#### 4.8.1 Dashboard

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-POR-001 | Membership status display | High | Functional |
| REQ-POR-002 | Days remaining | High | Functional |
| REQ-POR-003 | Check-in history | High | Functional |
| REQ-POR-004 | Body progress tracking | High | Functional |
| REQ-POR-005 | Payment history | High | Functional |

#### 4.8.2 Self-Service

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-POR-006 | Profile editing | High | Functional |
| REQ-POR-007 | Class booking | High | Functional |
| REQ-POR-008 | Class cancellation | Medium | Functional |
| REQ-POR-009 | Payment link access | High | Functional |
| REQ-POR-010 | Renewal request | Medium | Functional |

### 4.9 Configuration (REQ-CON-001)

#### 4.9.1 Gym Settings

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CON-001 | Tier selection (Basic/Pro/Enterprise) | High | Functional |
| REQ-CON-002 | Multi-branch support (Enterprise) | Medium | Functional |
| REQ-CON-003 | Business hours configuration | High | Functional |
| REQ-CON-004 | Branding customization | Medium | Functional |
| REQ-CON-005 | Feature toggles per tier | High | Functional |

#### 4.9.2 Roles & Permissions

| ID | Requirement | Priority | Type |
|----|-------------|----------|------|
| REQ-CON-006 | Role-based access control | High | Functional |
| REQ-CON-007 | Custom role creation | High | Functional |
| REQ-CON-008 | Field-level permissions | Medium | Functional |

---

## 5. Non-Functional Requirements

### 5.1 Performance

| ID | Requirement | Target |
|----|-------------|--------|
| NFR-001 | Page load time | < 3 seconds |
| NFR-002 | Check-in processing | < 1 second |
| NFR-003 | API response time | < 500ms |
| NFR-004 | Concurrent users | 100+ |

### 5.2 Reliability

| ID | Requirement |
|----|-------------|
| NFR-005 | 99.5% uptime |
| NFR-006 | Auto-checkout on system failure |
| NFR-007 | Data backup daily |

### 5.3 Usability

| ID | Requirement |
|----|-------------|
| NFR-008 | Maximum 5 clicks to any action |
| NFR-009 | Training time < 2 hours |
| NFR-010 | Mobile-responsive design |

### 5.4 Security

| ID | Requirement |
|----|-------------|
| NFR-011 | Role-based access control |
| NFR-012 | Data encryption at rest |
| NFR-013 | API authentication |
| NFR-014 | Audit logging |

### 5.5 Scalability

| ID | Requirement |
|----|-------------|
| NFR-015 | Support 1000+ members |
| NFR-016 | Multi-branch architecture |
| NFR-017 | Cloud deployment ready |

---

## 6. User Roles & Permissions

### 6.1 Roles Matrix

| Role | Permissions | Use Case |
|------|--------------|----------|
| **Front Desk** | Member: Create/Read/Write, Check-in: Create/Read, Billing: Read | Daily check-in, registration |
| **Trainer** | Member: Read, Class: Read/Write, Booking: Create/Read | Class delivery |
| **Manager** | Member: Full, Class: Full, Billing: Full, Reports: Read | Operations oversight |
| **Admin** | All + Settings, Users, Integrations | System administration |
| **Member** | Own Profile: Read/Write, Class: Book/Cancel, Portal: Full | Self-service |

### 6.2 Permission Rules

| Rule | Implementation |
|------|----------------|
| Staff can view all members | Role-based |
| Members see only own data | Owner-based |
| Check-in allowed without login | Public API with auth |
| Settings accessible to Admin only | Role: System Manager |
| Reports accessible to Manager+ | Role-based |

---

## 7. Feature Tier Matrix

| Feature | Basic | Pro | Enterprise |
|---------|-------|-----|------------|
| **Core** | | | |
| Member management | ✅ | ✅ | ✅ |
| Class scheduling | ✅ | ✅ | ✅ |
| Check-in tracking | ✅ | ✅ | ✅ |
| Membership plans | ✅ | ✅ | ✅ |
| Body measurements | ✅ | ✅ | ✅ |
| **Communications** | | | | |
| WhatsApp notifications | ❌ | ✅ | ✅ |
| **Payments** | | | |
| UPI payments | ❌ | ✅ | ✅ |
| **Access** | | | |
| MQTT/IoT control | ❌ | ❌ | ✅ |
| **Intelligence** | | | | |
| Churn prediction | ❌ | ❌ | ✅ |
| **Operations** | | | | |
| Multi-branch | ❌ | ❌ | ✅ |
| **Support** | | | | |
| Priority support | ❌ | ✅ | ✅ |

---

## 8. UI/UX Requirements

### 8.1 Design Principles

| Principle | Requirement |
|-----------|-------------|
| Simplicity | Maximum 5 clicks to any action |
| Consistency | Same patterns across all screens |
| Feedback | Immediate visual feedback on actions |
| Accessibility | WCAG 2.1 AA compliance |

### 8.2 Theme Requirements

| Element | Specification |
|--------|----------------|
| Dark mode | Default theme |
| Primary color | Orange (#FF6B2C) |
| Secondary color | Purple (#7C3AED) |
| Accent color | Green (#06D6A0) |
| Font (headings) | Outfit |
| Font (body) | Inter |

### 8.3 Responsive Breakpoints

| Breakpoint | Width | Target |
|------------|-------|--------|
| Mobile | < 768px | Phone |
| Tablet | 768px - 1024px | Tablet |
| Desktop | > 1024px | Desktop |

### 8.4 Staff Interface Requirements

| Requirement | Implementation |
|--------------|----------------|
| Quick check-in search | Search-as-you-type |
| One-click check-in | Icon button |
| Minimal fields | Only essential fields visible |
| Keyboard shortcuts | Alt+S: Search, Enter: Check-in |
| Large touch targets | Minimum 44px |

### 8.5 Member Portal Requirements

| Requirement | Implementation |
|--------------|----------------|
| Simple dashboard | Single-page view |
| Clear CTAs | Prominent action buttons |
| Progress visualization | Charts and graphs |
| Mobile-first | Touch-optimized |

---

## 9. Integration Requirements

### 9.1 Existing Integrations

| Integration | Status | Notes |
|-------------|--------|-------|
| WhatsApp Cloud API | Implemented | Pro+ tier |
| UPI Payments | Implemented | Pro+ tier |
| MQTT/IoT | Implemented | Enterprise |
| ERPNext | Native | Full integration |

### 9.2 Future Integrations

| Integration | Priority | Notes |
|-------------|----------|-------|
| Payment Gateway | Medium | Stripe, Razorpay |
| Email Service | Medium | SendGrid, SparkPost |
| SMS Gateway | Low | Twilio |
| Fitness Apps | Low | Fitbit, Apple Health |
| Calendar | Low | Google Calendar |

---

## 10. Data Requirements

### 10.1 Data Retention

| Data Type | Retention Period |
|-----------|------------------|
| Member records | Permanent |
| Check-in logs | 2 years |
| Payment logs | 7 years |
| Communication logs | 1 year |
| Churn predictions | 1 year |

### 10.2 Data Fields (Member)

| Field | Required | Type |
|-------|----------|------|
| member_name | Yes | Data |
| phone | Yes | Phone |
| email | No | Email |
| gender | No | Select |
| date_of_birth | No | Date |
| membership_status | Yes | Select |
| current_plan | No | Link |
| membership_expiry_date | No | Date |
| biometric_id | No | Data |
| branch | No | Link |

---

## 11. Implementation Roadmap

### Phase 1: Core Foundation (Week 1-2)

| Task | Description |
|------|-------------|
| P1T1 | Member management improvements |
| P1T2 | Quick check-in workflow |
| P1T3 | Basic reports |
| P1T4 | Staff role configuration |

### Phase 2: Member Experience (Week 3-4)

| Task | Description |
|------|-------------|
| P2T1 | Member portal enhancement |
| P2T2 | Class booking UI |
| P2T3 | Self-service profile |
| P2T4 | Payment history view |

### Phase 3: Extensions (Week 5-6)

| Task | Description |
|------|-------------|
| P3T1 | Email notifications |
| P3T2 | Personal training modules |
| P3T3 | Referral system |
| P3T4 | Merchandise basics |

### Phase 4: Intelligence (Week 7-8)

| Task | Description |
|------|-------------|
| P4T1 | Advanced analytics dashboard |
| P4T2 | Business intelligence |
| P4T3 | Custom report builder |
| P4T4 | Mobile app prep |

---

## 12. Success Metrics

### 12.1 Operational Metrics

| Metric | Target |
|--------|--------|
| Check-in time | < 5 seconds |
| New member registration | < 10 minutes |
| Class booking completion | < 1 minute |
| Payment processing | < 30 seconds |

### 12.2 Business Metrics

| Metric | Target |
|--------|--------|
| Member satisfaction | > 4.5/5 |
| Staff training time | < 2 hours |
| System uptime | 99.5% |
| Check-in accuracy | 100% |

---

## 13. Appendices

### Appendix A: Glossary

| Term | Definition |
|------|------------|
| **Tier** | Subscription level (Basic/Pro/Enterprise) |
| **Churn** | Member cancellation/attrition |
| **Surge pricing** | Dynamic price increase based on demand |
| **ERPNext** | Open-source ERP system |
| **UPI** | Unified Payments Interface (India) |
| **MQTT** | Message Queuing Telemetry Transport |
| **RFID** | Radio-Frequency Identification |

### Appendix B: Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | March 28, 2026 | Initial BRD creation |

---

*Document prepared by Kilo AI Assistant*  
*For Break & Build Gym Management System*