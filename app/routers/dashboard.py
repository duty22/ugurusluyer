{% extends "base.html" %}

{% block content %}

<div class="container mt-5">

    <h2>📬 MailCenter Dashboard</h2>

    <hr>

    <div class="row">

        <div class="col-md-3">
            <div class="card shadow p-3">
                <h5>📧 Hesaplar</h5>
                <h2>{{ stats.accounts }}</h2>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card shadow p-3">
                <h5>📥 Okunmamış</h5>
                <h2>{{ stats.unread }}</h2>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card shadow p-3">
                <h5>📨 Bugün Gelen</h5>
                <h2>{{ stats.today }}</h2>
            </div>
        </div>

        <div class="col-md-3">
            <div class="card shadow p-3">
                <h5>🔄 Son Senkronizasyon</h5>
                <h4>{{ stats.last_sync }}</h4>
            </div>
        </div>

    </div>

    <div class="mt-4">
        <a href="/" class="btn btn-primary">
            Giriş Sayfasına Dön
        </a>
    </div>

</div>

{% endblock %}