# Design Notes for Electronic Cash Counter System

## 📌 1. Overview

This document outlines the system architecture, key diagrams, and design prototypes used for the development of the Electronic Cash Counter System. It complements the source code and serves as a reference for both current and future developers.

---

## 📚 2. Class Diagram

![Class Diagram](design/class_diagram.jpeg)

The class diagram illustrates the relationships between the core components of the system such as `Account`, `Transaction`, `Customer`, `User`, `ChequeBookRequest`, and `StopPaymentRequest`. It helps define the structure and data handling strategy.

---

## 🧩 3. Prototype – Login Page

![Login Prototype](design/login_prototype.jpeg)

The login page serves as the entry point for users (Admin, Teller, Customer). This prototype guides the styling and UX decisions of the actual login interface in the system.

---

## 🏛️ 4. System Architecture / General Layout

![Overview Architecture](design/overview_architecture.jpeg)

This image outlines the overall workflow and interaction between the front-end, back-end, and database layers of the application.

---

## ✍️ 5. Notes

- The project follows the MVC architecture pattern using Django.
- Modular structure is enforced to promote scalability and easier maintenance.
- All user actions are audited for traceability and compliance.

---

## 📁 Folder Structure Reference

