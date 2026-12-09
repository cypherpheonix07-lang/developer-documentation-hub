# NexusLearn Deployment Guide

Complete step-by-step guide to deploy the NexusLearn E-Learning Platform to production.

---

## 📋 Prerequisites

Before you begin, ensure you have:

- [ ] GitHub repository with your code
- [ ] [Supabase account](https://supabase.com) (for database)
- [ ] [Vercel account](https://vercel.com) (for frontend)
- [ ] Docker installed locally (for backend containerization)
- [ ] Git installed and repository initialized
- [ ] Node.js and npm installed

---

## 🗄️ Step 1: Database Setup (Supabase)

### 1.1 Create Supabase Project

1. Go to [supabase.com](https://supabase.com) and sign in
2. Click **"New Project"**
3. Configure your project:
   - **Name**: `nexuslearn-db` (or your preferred name)
   - **Database Password**: Choose a strong password (save this!)
   - **Region**: Select closest to your users
   - **Pricing Plan**: Start with Free tier
4. Click **"Create new project"** and wait for provisioning (~2 minutes)

### 1.2 Get Database Connection String

1. In your Supabase project dashboard, go to **Settings** → **Database**
2. Scroll down to **Connection String** section
3. Select **"URI"** tab
4. Copy the connection string (format: `postgresql://postgres.[project-ref]:[password]@aws-0-[region].pooler.supabase.com:6543/postgres`)
5. Replace `[YOUR-PASSWORD]` with your actual database password

> [!IMPORTANT]
> Save this connection string securely - you'll need it for the `.env` file

### 1.3 Configure Environment Variables

1. Copy the example environment file:

   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your Supabase connection string:

   ```env
   # Database
   DATABASE_URL="postgresql://postgres.[project-ref]:[password]@aws-0-[region].pooler.supabase.com:6543/postgres"

   # JWT Secrets (generate these next)
   JWT_ACCESS_SECRET="your_access_secret_here"
   JWT_REFRESH_SECRET="your_refresh_secret_here"

   # API Configuration
   PORT=3000
   NODE_ENV=production
   ```

### 1.4 Generate JWT Secrets

Run these commands to generate secure secrets:

```bash
# Generate Access Secret
openssl rand -base64 32

# Generate Refresh Secret
openssl rand -base64 32
```

Copy each output and paste into your `.env` file.

### 1.5 Push Database Schema

Now push your Prisma schema to Supabase:

```bash
# From project root
npm run db:generate
npm run db:push
```

You should see output like:

```
✓ Generated Prisma Client
✓ Database schema synced successfully
```

### 1.6 Seed Initial Content

Populate your database with sample courses and users:

```bash
# From project root
npx tsx packages/database/prisma/seed.ts
```

This creates:

- ✅ **2 Users**:
  - Instructor: `kyle@nexuslearn.com` (password: `password123`)
  - Student: `student@example.com` (password: `password123`)
- ✅ **2 Courses**: Advanced React & System Design
- ✅ Modules, lessons, and quizzes

> [!TIP]
> You can verify the data in Supabase Dashboard → Table Editor

---

## 🐳 Step 2: Backend Deployment (Docker)

### 2.1 Create Dockerfile for API

Create `apps/api/Dockerfile`:

```dockerfile
FROM node:20-alpine AS base

# Install dependencies only when needed
FROM base AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app

# Copy package files
COPY package*.json ./
COPY apps/api/package*.json ./apps/api/
COPY packages/database/package*.json ./packages/database/

# Install dependencies
RUN npm ci

# Rebuild the source code only when needed
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Generate Prisma Client
RUN npm run db:generate

# Build the API
RUN npm run build -w apps/api

# Production image
FROM base AS runner
WORKDIR /app

ENV NODE_ENV=production

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nestjs

# Copy necessary files
COPY --from=builder /app/apps/api/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/packages/database/node_modules/.prisma ./node_modules/.prisma

USER nestjs

EXPOSE 3000

CMD ["node", "dist/main"]
```

### 2.2 Create .dockerignore

Create `apps/api/.dockerignore`:

```
node_modules
npm-debug.log
.env
.env.local
.git
.gitignore
README.md
.next
.turbo
dist
build
coverage
```

### 2.3 Build Docker Image

```bash
cd apps/api

docker build -t nexuslearn-api:latest .
```

### 2.4 Run Docker Container Locally (Testing)

Test the container locally before deploying:

```bash
docker run -p 3000:3000 \
  -e DATABASE_URL="your_supabase_connection_string" \
  -e JWT_ACCESS_SECRET="your_access_secret" \
  -e JWT_REFRESH_SECRET="your_refresh_secret" \
  -e PORT=3000 \
  nexuslearn-api:latest
```

Visit `http://localhost:3000` to verify the API is running.

### 2.5 Deploy Options

#### Option A: Docker Hub + Cloud VM

1. **Push to Docker Hub**:

   ```bash
   docker tag nexuslearn-api:latest yourusername/nexuslearn-api:latest
   docker push yourusername/nexuslearn-api:latest
   ```

2. **Deploy to VM** (AWS EC2, DigitalOcean, etc.):
   ```bash
   ssh your-server
   docker pull yourusername/nexuslearn-api:latest
   docker run -d -p 3000:3000 \
     -e DATABASE_URL="..." \
     -e JWT_ACCESS_SECRET="..." \
     -e JWT_REFRESH_SECRET="..." \
     --restart unless-stopped \
     --name nexuslearn-api \
     yourusername/nexuslearn-api:latest
   ```

#### Option B: Railway (with Docker)

1. Go to [railway.app](https://railway.app)
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Select your repository
4. Railway will auto-detect the Dockerfile
5. Add environment variables in Railway dashboard
6. Deploy and copy the public URL

#### Option C: Render (with Docker)

1. Go to [render.com](https://render.com)
2. Click **"New"** → **"Web Service"**
3. Connect your GitHub repo
4. Configure:
   - **Environment**: Docker
   - **Dockerfile Path**: `apps/api/Dockerfile`
   - Add environment variables
5. Deploy

> [!NOTE]
> Your backend API will be accessible at `https://your-api-domain.com`

---

## 🌐 Step 3: Frontend Deployment (Vercel)

### 3.1 Prepare for Deployment

Ensure `apps/web/.env.local` has:

```env
NEXT_PUBLIC_API_URL=https://your-api-domain.com
NEXT_PUBLIC_SOCKET_URL=https://your-api-domain.com
```

### 3.2 Deploy to Vercel

1. Go to [vercel.com](https://vercel.com) and sign in
2. Click **"Add New"** → **"Project"**
3. Import your GitHub repository
4. Configure build settings:
   - **Framework Preset**: Next.js
   - **Root Directory**: `apps/web`
   - **Build Command**: Leave default or use:
     ```bash
     cd ../.. && npx turbo build --filter=nexuslearn-web
     ```
   - **Output Directory**: `.next`
   - **Install Command**: `npm install`

5. Add Environment Variables:

   ```
   NEXT_PUBLIC_API_URL=https://your-api-domain.com
   NEXT_PUBLIC_SOCKET_URL=https://your-api-domain.com
   ```

6. Click **"Deploy"**

### 3.3 Custom Domain (Optional)

1. In Vercel dashboard, go to **Settings** → **Domains**
2. Click **"Add"**
3. Enter your custom domain (e.g., `nexuslearn.com`)
4. Follow DNS configuration instructions
5. Wait for DNS propagation (~24 hours)

---

## ✅ Step 4: Post-Deployment Verification

### 4.1 Health Checks

Test your deployed endpoints:

```bash
# Backend API Health
curl https://your-api-domain.com

# Frontend
curl https://your-app.vercel.app
```

### 4.2 Feature Testing Checklist

- [ ] **Authentication**
  - [ ] User registration works
  - [ ] Login with email/password
  - [ ] JWT tokens are issued
  - [ ] Refresh token flow works

- [ ] **Course Features**
  - [ ] Browse courses page loads
  - [ ] Course details display correctly
  - [ ] Enroll in a course
  - [ ] Access course content

- [ ] **Interactive Features**
  - [ ] Take a quiz
  - [ ] Submit quiz answers
  - [ ] View quiz results
  - [ ] Progress tracking works

- [ ] **Real-time Features**
  - [ ] Join live classroom
  - [ ] Chat messages send/receive
  - [ ] Whiteboard collaboration

- [ ] **User Profile**
  - [ ] View profile
  - [ ] View enrolled courses
  - [ ] View certificates (if earned)

### 4.3 Test Credentials

Use the seeded accounts to test:

**Instructor Account:**

- Email: `kyle@nexuslearn.com`
- Password: `password123`

**Student Account:**

- Email: `student@example.com`
- Password: `password123`

---

## 🐛 Step 5: Troubleshooting

### Database Connection Issues

**Problem**: `Error: Can't reach database server`

**Solutions**:

1. Verify `DATABASE_URL` in your `.env` file
2. Check Supabase project is active (not paused)
3. Ensure connection string includes `?sslmode=require` for production
4. Verify IP allowlist in Supabase → Settings → Database (set to allow all: `0.0.0.0/0`)

### Build Failures

**Vercel Build Fails**:

1. Check build logs in Vercel dashboard
2. Ensure monorepo `turbo.json` is correctly configured
3. Verify all dependencies are in `package.json`
4. Check Node.js version compatibility

**Docker Build Fails**:

1. Ensure Dockerfile is in `apps/api/`
2. Verify all paths in Dockerfile are correct
3. Check that Prisma generates successfully
4. Run `docker build` with `--no-cache` flag

### WebSocket Connection Issues

**Problem**: Real-time features not working

**Solutions**:

1. Verify `NEXT_PUBLIC_SOCKET_URL` matches your backend URL
2. Check CORS configuration in `apps/api/src/main.ts`:
   ```typescript
   app.enableCors({
     origin: ["https://your-frontend.vercel.app"],
     credentials: true,
   });
   ```
3. For Railway: WebSockets work by default
4. For Render: Requires paid plan for WebSocket support

### Environment Variables Not Loading

**Problem**: `process.env.VARIABLE is undefined`

**Solutions**:

1. Ensure variables start with `NEXT_PUBLIC_` for client-side access
2. Rebuild and redeploy after adding env vars
3. Check Vercel → Settings → Environment Variables
4. Verify `.env` is NOT committed to Git (check `.gitignore`)

---

## 📊 Step 6: Monitoring & Maintenance

### 6.1 View Logs

**Vercel Logs**:

1. Dashboard → Your Project → Deployments
2. Click on deployment → View Function Logs
3. Real-time logs show errors and requests

**Backend Logs (Docker)**:

```bash
# View container logs
docker logs nexuslearn-api

# Follow logs in real-time
docker logs -f nexuslearn-api

# Last 100 lines
docker logs --tail 100 nexuslearn-api
```

### 6.2 Database Backups

**Supabase**:

- Free tier: Manual backups only
- Pro tier: Automatic daily backups
- Export data: Dashboard → Database → Backups

**Manual Backup**:

```bash
# Using pg_dump
pg_dump "your_supabase_connection_string" > backup_$(date +%Y%m%d).sql
```

### 6.3 Performance Monitoring

**Vercel Analytics**:

1. Project Settings → Analytics
2. Enable Web Analytics (free)
3. Monitor Core Web Vitals, page views, and performance

**Backend Monitoring**:

- Consider adding tools like:
  - **Sentry** for error tracking
  - **LogRocket** for session replay
  - **DataDog** or **New Relic** for APM

---

## 🚀 Step 7: CI/CD Setup (Bonus)

### 7.1 Automatic Deployments

**Vercel**: Already auto-deploys on Git push to main branch

**Backend CI/CD** (GitHub Actions):

Create `.github/workflows/deploy-backend.yml`:

```yaml
name: Deploy Backend

on:
  push:
    branches: [main]
    paths:
      - "apps/api/**"
      - "packages/**"

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Build and Push Docker Image
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
          docker build -t ${{ secrets.DOCKER_USERNAME }}/nexuslearn-api:latest ./apps/api
          docker push ${{ secrets.DOCKER_USERNAME }}/nexuslearn-api:latest

      - name: Deploy to Server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.SERVER_HOST }}
          username: ${{ secrets.SERVER_USER }}
          key: ${{ secrets.SSH_PRIVATE_KEY }}
          script: |
            docker pull ${{ secrets.DOCKER_USERNAME }}/nexuslearn-api:latest
            docker stop nexuslearn-api || true
            docker rm nexuslearn-api || true
            docker run -d -p 3000:3000 \
              -e DATABASE_URL="${{ secrets.DATABASE_URL }}" \
              -e JWT_ACCESS_SECRET="${{ secrets.JWT_ACCESS_SECRET }}" \
              -e JWT_REFRESH_SECRET="${{ secrets.JWT_REFRESH_SECRET }}" \
              --name nexuslearn-api \
              ${{ secrets.DOCKER_USERNAME }}/nexuslearn-api:latest
```

Add secrets in GitHub: **Settings** → **Secrets and variables** → **Actions**

---

## 📝 Step 8: Next Steps

Now that your platform is deployed:

1. **Content Management**
   - [ ] Add more courses via seed script or admin panel
   - [ ] Upload course materials and videos
   - [ ] Create quiz questions

2. **Security Hardening**
   - [ ] Enable rate limiting
   - [ ] Implement CAPTCHA for registration
   - [ ] Set up WAF (Web Application Firewall)
   - [ ] Enable HTTPS only

3. **Feature Enhancements**
   - [ ] Email notifications (SendGrid, AWS SES)
   - [ ] File uploads (AWS S3, Cloudinary)
   - [ ] Video streaming (Mux, Cloudflare Stream)
   - [ ] Payment integration (Stripe)

4. **Analytics & SEO**
   - [ ] Google Analytics integration
   - [ ] Social media meta tags
   - [ ] Sitemap generation
   - [ ] SEO optimization

---

## 📞 Support & Resources

- **Supabase Docs**: https://supabase.com/docs
- **Vercel Docs**: https://vercel.com/docs
- **Docker Docs**: https://docs.docker.com
- **NestJS Deployment**: https://docs.nestjs.com/deployment
- **Next.js Deployment**: https://nextjs.org/docs/deployment

---

## 🎉 Congratulations!

Your NexusLearn E-Learning Platform is now live! 🚀

**Your URLs:**

- Frontend: `https://your-app.vercel.app`
- Backend API: `https://your-api-domain.com`
- Database: Supabase Dashboard

Happy teaching and learning! 📚✨
