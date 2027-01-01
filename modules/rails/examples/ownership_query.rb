# Scope a task lookup to the current user's projects.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-rails-specialized-agents.md
task = Task.joins(:project)
           .where(projects: { user_id: current_user.id })
           .find(params[:id])
