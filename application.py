from flask import Flask,render_template

FAI=Flask(__name__)

@FAI.route('/htmlpage')
def htmlpage():
    return render_template('htmlpage.html',name='Mahesh kumar',age='25')

@FAI.route('/image_insert')
def image_insert():
    return render_template('image_insert.html')

if __name__ =='__main__':
    FAI.run(debug=True)