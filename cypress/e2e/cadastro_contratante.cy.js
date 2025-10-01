describe("Cadastro de usuário", ()=>{
    it("Deve preencher e enviar o formulário", ()=>{
        cy.visit("http://127.0.0.1:8000/cadastro")

        //Preencha campos do formulário
        cy.get("input[name='tipo_usuario'][value='contratante']").check()
        cy.get("input[name='nome']").type("João")
        cy.get("input[name='sobrenome']").type(" da Silva")
        cy.get("input[name='nome_usuario']").type("joaozinhokbuloso")
        cy.get("input[name='email']").type("joaozinhodoviolao@gmail.com")
        cy.get("input[name='cpf']").type("147.258.369-12")
        cy.get("select[name='genero']").select("1")
        cy.get("input[name='telefone']").type("28999142536")
        cy.get("input[name='data_nascimento']").type("01/01/1990")
        cy.get("input[name='cep']").type("29310258")
        cy.get("input[name='logradouro']").type("Rua João da Musica")
        cy.get("input[name='numero']").type("10")
        cy.get("input[name='bairro']").type("BNH")
        cy.get("input[name='cidade']").type("Cachoeiro de Itapemirim")
        cy.get("select[name='estado']").select("1") //Só tem valor 1 na hora de escolher o estado.
        cy.get("input[name='complemento']").type("Em frente a casa das palhetas")
        cy.get("input[name='senha']").type("123456789")
        cy.get("input[name='confirmacao_senha']").type("123456789")

        cy.get('button[type="submit"]').click()
        cy.contains("Cadastro concluído com sucesso!").should('be.visible')
    })
})