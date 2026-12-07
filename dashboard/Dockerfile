FROM php:7.4-apache

# Hna zedna installation dyal pdo w pdo_mysql
RUN docker-php-ext-install mysqli pdo pdo_mysql && docker-php-ext-enable mysqli pdo_mysql

COPY . /var/www/html/