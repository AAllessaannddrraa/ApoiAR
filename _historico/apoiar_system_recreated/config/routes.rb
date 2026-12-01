
Rails.application.routes.draw do
  root 'pages#home'

  devise_for :usuarios

  devise_scope :usuario do
    get '/login', to: 'devise/sessions#new'
  end

  # Namespace for administrative actions
  namespace :admin do
    resources :usuarios, only: [:index, :show, :destroy]
    resources :reports, only: [:index, :show]
    get 'dashboard', to: 'dashboard#index'
  end

  # Namespace for supervisor actions
  namespace :supervisora do
    resources :apoios, only: [:index, :show, :create, :update, :destroy]
    resources :cuidadores, only: [:index, :show]
    resources :clientes, only: [:index, :show]
  end

  # Namespace for RH actions
  namespace :rh do
    resources :cuidadores, only: [:index, :create, :update, :destroy]
  end

  # Namespace for financial actions
  namespace :financeiro do
    resources :payments, only: [:index, :show]
    resources :reports, only: [:index]
  end

  # Client-facing routes
  resources :clientes, only: [:create, :update, :destroy] do
    resources :solicitations, only: [:create, :show]
  end

  # Public routes
  resources :servicos, only: [:index, :show]
  resources :notifications, only: [:index, :update, :destroy]
end

# Rotas adicionadas automaticamente para corrigir lacunas

  resources :pacientes
  resources :turnos
  resources :sessoes
  resources :home_matches

  get 'dashboard/admin_dashboard', to: 'dashboard#admin_dashboard'
