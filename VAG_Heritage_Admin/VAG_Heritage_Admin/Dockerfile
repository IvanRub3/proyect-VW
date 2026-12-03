FROM php:8.4-apache
RUN mkdir -p /var/lib/vag && chown www-data:www-data /var/lib/vag && chmod 700 /var/lib/vag \
 && a2enmod rewrite
COPY deploy/apache.conf /etc/apache2/sites-available/000-default.conf
COPY public/ /var/www/html/
COPY private/ /var/www/private/
ENV VAG_STORE=/var/lib/vag
EXPOSE 80
