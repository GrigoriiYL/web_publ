s = "{"
sc = "}"
for el in ['job', 'work_size', "collaborators", "start_date", "end_date"]:
    print(
        f"""<p>
        {s}{{form.{el}.label}}{sc}<br>
        {s}{{form.{el}(class="form-control")}}{sc}<br>
        {{% for error in form.team_leader.errors %}}
            <p class="alert alert-danger" role="alert">
                {s}{{error}}{sc}
            </p>
        {{%endfor%}}
    </p>""")
