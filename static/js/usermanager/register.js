document.addEventListener('alpine:init', () => {
    Alpine.data('pageApp', () => ({
        hasErrors: false,
        errors: ['error 1', 'error 2'],
        registerData: {},
        success: false,

        async handleRegisterSubmit(post_url) {
            this.hasErrors = false;
            this.errors = [];
            const csrftoken = getCookie('csrftoken');
            const response = await fetch(post_url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrftoken
                },
                body: JSON.stringify(this.registerData)
            });
            const data = await response.json();

            if (!response.ok) {
                //console.error('Server error:', data.message);
                this.hasErrors = true;

                if (data.message && typeof data.message === 'object') {
                    this.errors = Object.values(data.message).flat();
                } else if (typeof data.message === 'string') {
                    this.errors.push(data.message);
                } else {
                    console.error('Server error:', data);
                    this.errors.push('So sorry - an unknown error occurred! Try again?');
                }
                return;
            } else {
                this.success = true;
            }
        },

        initPage() {
        },
    }));
});