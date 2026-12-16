from flask import Flask, Blueprint

users_bp=Blueprint('users',
                   __name__,
                   url_prefix="/users")
@users_bp.route('/')
def users():
    return "user page"
@users_bp.route('/profile')
def profile():
    return "profile page"
