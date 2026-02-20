
module.exports = {
    apps: [
        {
            name: "tax-advisor-backend",
            script: "python",
            args: "-m uvicorn app.main:app --host 0.0.0.0 --port 8000",
            cwd: "./",
            env: {
                NODE_ENV: "production",
            },
        },
    ],
};
