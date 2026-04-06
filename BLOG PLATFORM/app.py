from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

posts = []

@app.route('/')
def index():
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')

        posts.append({
            'title': title,
            'content': content
        })

        return redirect('/')
    
    return render_template('create.html')

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):
    if request.method == 'POST':
        posts[index]['title'] = request.form.get('title')
        posts[index]['content'] = request.form.get('content')
        return redirect('/')
    
    return render_template('edit.html', post=posts[index], index=index)

@app.route('/delete/<int:index>')
def delete(index):
    posts.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)