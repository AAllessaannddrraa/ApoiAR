
class CuidadoresController < ApplicationController
  before_action :authenticate_usuario!
  before_action :ensure_rh

  def index
    @cuidadores = Cuidador.all
  end

  def new
    @cuidador = Cuidador.new
  end

  def create
    @cuidador = Cuidador.new(cuidador_params)
    if @cuidador.save
      flash[:notice] = 'Cuidador cadastrado com sucesso.'
      redirect_to cuidadores_path
    else
      flash[:alert] = 'Erro ao cadastrar cuidador.'
      render :new
    end
  end

  private

  def ensure_rh
    redirect_to root_path, alert: "Acesso negado!" unless current_usuario&.rh?
  end

  def cuidador_params
    params.require(:cuidador).permit(:nome, :numero_contato, :email, :endereco, :habilidades, :disponibilidade)
  end
end
