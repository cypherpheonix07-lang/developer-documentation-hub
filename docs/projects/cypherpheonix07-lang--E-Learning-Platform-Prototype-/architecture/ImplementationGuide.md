# NexusLearn Implementation Guide

This guide provides a deep dive into the technical implementation of the NexusLearn monorepo.

## 1. Backend Architecture (NestJS)
The backend is built with NestJS and uses Fastify for high-performance HTTP networking.

### Authentication
- **at.strategy.ts**: Handles JWT Access Token verification from the `Authorization` header.
- **rt.strategy.ts**: Handles JWT Refresh Token verification.
- **AuthService**: Manages user validation (Argon2), token generation, and account creation.

### Real-time Classroom
- **ClassroomGateway**: A Socket.io gateway handling:
    - `join_room`: Grouping users into course-specific channels.
    - `draw_event`: Real-time whiteboard synchronization.
    - `send_message`: Instant messaging within the classroom.

### Database
- **PrismaModule**: Global module providing `PrismaService`.
- **schema.prisma**: Defines `User`, `Course`, `Module`, `Lesson`, `Assessment`, and `Progress` models.

## 2. Frontend Architecture (Next.js)
The frontend uses Next.js 14 with the App Router.

### State Management
- **useStore.ts**: A Zustand store for managing `user` session and lesson `progress`.

### Hooks
- **useSocket.ts**: Manages the socket lifecycle, providing the `socket` instance and `isConnected` status.

### Components
- **LiveClassroom.tsx**: Integrates the canvas API for the whiteboard and a real-time reactive chat interface.
- **Quiz.tsx**: Features a state-driven questionnaire with timer and automated score calculation.
- **AnalyticsDashboard.tsx**: Uses `recharts` to visualize student performance data.

## 3. Development Workflow
- **Monorepo Management**: Handled by Turborepo. Run `bun run build` at the root to build all projects.
- **Type Safety**: Shared types in `packages/types` ensure consistency between API and Web.
